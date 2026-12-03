"""Prepare matching SKY130A benches and explicitly timed RCA4 stimuli."""
import argparse
import csv
from itertools import product
import json
import os
from pathlib import Path
import re

A = tuple(f'A{i}' for i in range(4))
B = tuple(f'B{i}' for i in range(4))
INPUTS = (*A, *B, 'Cin')
SUM = tuple(f'S{i}' for i in range(4))
OUTPUTS = (*SUM, 'Cout')
CARRIES = ('C1', 'C2', 'C3')
PORTS = (*INPUTS, *OUTPUTS, 'VDD', 'GND')
VDD, LOAD_FF, EDGE_PS, STEP_PS = 1.8, 10, 100, 10
BATCH_SIZE, BATCH_COUNT, XSCHEM_BATCH = 25, 4, 2
STATE_PS = 20000
BATCH_PS = 2 * BATCH_SIZE * STATE_PS
MODELS = Path(os.environ['PDK_ROOT']) / os.environ['PDK'] / 'libs.tech/ngspice/sky130.lib.spice'


def bits(state, is_fa=False):
    if is_fa:
        return state
    a, b, cin = state
    return tuple((v >> i) & 1 for v in (a, b) for i in range(4)) + (cin,)


def cases(is_fa=False):
    if is_fa:
        return [('referencia_111_a_101', (1, 1, 1), (1, 0, 1), 0),
                ('referencia_101_a_111', (1, 0, 1), (1, 1, 1), 0)]
    directed = []
    for a in range(16):
        b = 15 ^ a
        directed.extend([('propaga_Cin_subida', (a, b, 0), (a, b, 1), 0),
                         ('propaga_Cin_bajada', (a, b, 1), (a, b, 0), 0)])
    for bit, blockers in enumerate(((0, 0), (1, 1))):
        for stage in range(1, 4):
            mask = 1 << stage
            a = (15 & ~mask) | (blockers[0] << stage)
            b = blockers[1] << stage
            directed.extend([(f'bloqueo_FA{stage}_AB{bit * 11:02d}', (a, b, 0), (a, b, 1), 0),
                             (f'hazard_bloqueo_FA{stage}_AB{bit * 11:02d}', (a, b | 1, 1), (a, b, 1), 0)])
    for a_upper in range(0, 16, 2):
        b_upper = a_upper ^ 14
        old = (a_upper | 1, b_upper | 1, 1)
        new = (a_upper | 1, b_upper, 1)
        directed.extend([('hazard_FA0_111_a_101', old, new, 0),
                         ('hazard_FA0_inverso', new, old, 0),
                         ('hazard_FA0_111_a_011', old, (a_upper, b_upper | 1, 1), 0),
                         ('genera_FA0_y_propaga', (a_upper | 1, b_upper, 0),
                          (a_upper | 1, b_upper | 1, 0), 0)])
    for old, new in [((0, 0, 0), (15, 15, 1)), ((15, 15, 1), (0, 0, 0)),
                     ((15, 0, 1), (0, 15, 1)), ((0, 15, 1), (15, 0, 1)),
                     ((5, 10, 1), (10, 5, 1)), ((12, 3, 1), (3, 12, 1)),
                     ((7, 8, 0), (8, 7, 1)), ((9, 6, 0), (6, 9, 1))]:
        for delay in (0, 120, -120):
            directed.append(('multientrada', old, new, delay))
    return directed


def schedule(is_fa=False, batch=None):
    stimulus = cases(is_fa)
    state_ps = 12000 if is_fa else STATE_PS
    first_case = batch * BATCH_SIZE if batch is not None else 0
    if batch is not None:
        stimulus = stimulus[first_case:first_case+BATCH_SIZE]
    pins = ('A', 'B', 'Cin') if is_fa else INPUTS
    previous = bits(stimulus[0][1], is_fa)
    points = [[(0, val)] for val in previous]
    rows = []
    for i, (name, old, new, skew) in enumerate(stimulus):
        first = bits(old, is_fa)
        last = bits(new, is_fa)
        order = [j for j, (a, b) in enumerate(zip(first, last)) if a != b]
        if skew < 0:
            order.reverse()
        offsets = {j: rank * abs(skew) for rank, j in enumerate(order)}
        reset = 2 * i * state_ps
        start = reset + state_ps
        rows.append(dict(caso=first_case+i, clase=name, origen=old, destino=new, inicio_ps=start,
                         fin_ps=start + state_ps,
                         desfases_ps={pins[j]: delay for j, delay in offsets.items()}))
        for j, trace in enumerate(points):
            if first[j] != previous[j]:
                trace.extend([(reset, previous[j]), (reset + EDGE_PS, first[j])])
            if j in offsets:
                edge = start + offsets[j]
                trace.extend([(edge, first[j]), (edge + EDGE_PS, last[j])])
        previous = last
    return rows, points, 2 * len(rows) * state_ps


def pwl(points):
    segments = [' '.join(f'{t}p {v * VDD:g}' for t, v in points[i:i+10])
                for i in range(0, len(points), 10)]
    return 'PWL(' + '\n+ '.join(segments) + ')'


def vectors(inputs, outputs, carries, xdut=True):
    return ' '.join([*(f'v({p})' for p in (*inputs, *outputs)),
                     *(f'v(xdut.{p.lower()})' if xdut else f'v({p})' for p in carries)])


def controls(stop, filename, nodes):
    return ['.control', 'set wr_singlescale', 'set numdgt=12', 'set wr_vecnames',
            f'tran {STEP_PS}p {stop}p 0 {STEP_PS}p', f'wrdata {filename} {nodes}',
            'quit', '.endc']


def stimulus_file(name, rows):
    serialized = json.dumps(rows, indent=2) + '\n'
    table = Path(f'{name}.json')
    if table.exists():
        assert table.read_text() == serialized, name
        return
    table.write_text(serialized)
    pins = ('A', 'B', 'Cin') if name == 'estimulos_FA' else INPUTS
    with table.with_suffix('.csv').open('w', newline='') as stream:
        writer = csv.writer(stream)
        writer.writerow(['caso', 'clase', 'origen', 'destino', 'inicio_ps', 'fin_ps',
                         *(f'offset_{pin}_ps' for pin in pins)])
        for row in rows:
            writer.writerow([row[key] for key in ('caso','clase','origen','destino','inicio_ps','fin_ps')]
                            + [row['desfases_ps'].get(pin, '') for pin in pins])


def generate(mode, source, is_fa):
    inputs = ('A', 'B', 'Cin') if is_fa else INPUTS
    outputs = ('S', 'Cout') if is_fa else OUTPUTS
    carries = ('S1', 'C1', 'C2') if is_fa else CARRIES
    cell = ('FULL_ADDER' if is_fa else 'RCA4') + ('_RC' if mode == 'post' else '')
    prefix = f'{"FA" if is_fa else "RCA4"}_{mode}'
    netlist = source.read_text()
    top = re.search(rf'^\.subckt {cell} (.+)$', netlist, re.I | re.M)
    assert top, (source, cell)
    pins = top[1].split()
    assert {p.upper() for p in pins} == {p.upper() for p in (*inputs, *outputs, 'VDD', 'GND')}
    assert all(re.search(rf'(?i)(?<!\S){p}(?!\S)', netlist) for p in carries)
    inc = f'{prefix}.inc'
    Path(inc).write_text(re.sub(r'(?mi)^\.end[ \t]*$', '', netlist))
    nodes = vectors(inputs, outputs, carries)
    common = [f'{cell} {mode} TT 27 C 1.8 V',
              f'.lib "{MODELS}" tt', '.temp 27', f'.include {inc}', 'VVDD VDD 0 1.8',
              f'xDUT {" ".join("0" if p.upper() == "GND" else p for p in pins)} {cell}',
              *(f'CL{p} {p} 0 {LOAD_FF}f' for p in outputs)]
    for batch in ((None,) if is_fa else range(BATCH_COUNT)):
        rows, waves, stop = schedule(is_fa, batch)
        suffix = '' if batch is None else f'_{batch:02d}'
        stimulus_file(('estimulos_FA' if is_fa else 'estimulos_RCA4') + suffix, rows)
        control = controls(stop, f'{prefix}_tran{suffix}.tsv', nodes)
        if not is_fa and mode == 'post':
            control.insert(1, 'save '+nodes)
        transient = [*common, *(f'V{p} {p} 0 {pwl(w)}' for p,w in zip(inputs,waves)),
                     *control, '.end']
        Path(f'{prefix}_tran{suffix}.spice').write_text('\n'.join(transient) + '\n')
    if is_fa:
        return
    dc = [*common, *(f'V{p} {p} 0 0' for p in inputs), '.control',
          'set wr_singlescale', 'set numdgt=12']
    if mode == 'post':
        dc.append('save '+nodes)
    for i, state in enumerate(product(range(16), range(16), range(2))):
        dc.extend(f'alter V{p} {v * VDD:g}' for p, v in zip(inputs, bits(state)))
        dc.extend(['op', f'let idx = {i}', 'setscale idx',
                   f'wrdata {prefix}_dc.tsv {nodes}', 'set appendwrite'])
    dc.extend(['quit', '.endc', '.end'])
    Path(f'{prefix}_dc.spice').write_text('\n'.join(dc) + '\n')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('mode', choices=('pre', 'post'))
    parser.add_argument('source', type=Path)
    parser.add_argument('--fa', action='store_true')
    args = parser.parse_args()
    generate(args.mode, args.source, args.fa)
