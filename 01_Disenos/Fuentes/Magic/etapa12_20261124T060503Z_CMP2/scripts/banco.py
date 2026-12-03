"""Prepare matching SKY130A benches and explicitly timed CMP2 stimuli."""
import argparse
import csv
import json
import os
from pathlib import Path
import re

INPUTS = ('A1','A0','B1','B0')
OUTPUTS = ('GT','EQ','LT')
INTERNALS = ('E1','E0')
PORTS = (*INPUTS,*OUTPUTS,'VDD','GND')
VDD, LOAD_FF, EDGE_PS, STEP_PS = 1.8, 10, 100, 10
BATCH_SIZE, BATCH_COUNT, XSCHEM_BATCH = 28, 4, 3
STATE_PS = 20000
BATCH_PS = 2 * BATCH_SIZE * STATE_PS
MODELS = Path(os.environ['PDK_ROOT']) / os.environ['PDK'] / 'libs.tech/ngspice/sky130.lib.spice'


def bits(code):
    return tuple((code >> i) & 1 for i in (3,2,1,0))


def cases():
    there = [('un_bit',a,a ^ (1<<i),0) for a in range(16) for i in range(4)]
    pairs = [(0,15),(5,10),(3,12),(6,9),(4,11),(1,10),(2,7),(8,13)]
    for a,b in pairs:
        for src,dst in ((a,b),(b,a)):
            for mode,skew in (('alineado',0),('desfase_directo',120),('desfase_inverso',-120)):
                there.append((mode,src,dst,skew))
    assert len(there)==BATCH_SIZE*BATCH_COUNT
    return there


def schedule(batch):
    stimulus = cases()
    state_ps = STATE_PS
    first_case = batch * BATCH_SIZE
    stimulus = stimulus[first_case:first_case+BATCH_SIZE]
    pins = INPUTS
    previous = bits(stimulus[0][1])
    points = [[(0, val)] for val in previous]
    rows = []
    for i, (name, old, new, skew) in enumerate(stimulus):
        first = bits(old)
        last = bits(new)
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
    pins = INPUTS
    with table.with_suffix('.csv').open('w', newline='') as stream:
        writer = csv.writer(stream)
        writer.writerow(['caso', 'clase', 'origen', 'destino', 'inicio_ps', 'fin_ps',
                         *(f'offset_{pin}_ps' for pin in pins)])
        for row in rows:
            writer.writerow([row[key] for key in ('caso','clase','origen','destino','inicio_ps','fin_ps')]
                            + [row['desfases_ps'].get(pin, '') for pin in pins])


def generate(mode, source):
    cell = 'CMP2' + ('_RC' if mode == 'post' else '')
    prefix = f'CMP2_{mode}'
    netlist = source.read_text()
    top = re.search(rf'^\.subckt {cell} (.+)$', netlist, re.I | re.M)
    assert top, (source, cell)
    pins = top[1].split()
    assert [p.upper() for p in pins] == [p.upper() for p in PORTS], pins
    for p in INTERNALS:
        assert re.search(rf'(?i)(?<!\S){p}(?!\S)', netlist), p
    inc = f'{prefix}.inc'
    Path(inc).write_text(re.sub(r'(?mi)^\.end[ \t]*$', '', netlist))
    nodes = vectors(INPUTS, OUTPUTS, INTERNALS)
    common = [f'{cell} {mode} TT 27 C 1.8 V',
              f'.lib "{MODELS}" tt', '.temp 27',f'.include {inc}','VVDD VDD 0 1.8',
              f'xDUT {" ".join("0" if p.upper()=="GND" else p for p in pins)} {cell}',
              *(f'CL{p} {p} 0 {LOAD_FF}f' for p in OUTPUTS)]
    for batch in range(BATCH_COUNT):
        rows,waves,stop = schedule(batch)
        suffix = f'_{batch:02d}'
        stimulus_file('estimulos_CMP2'+suffix,rows)
        control = controls(stop,f'{prefix}_tran{suffix}.tsv',nodes)
        control.insert(1,'save '+nodes)
        transient = [*common,*(f'V{p} {p} 0 {pwl(w)}' for p,w in zip(INPUTS,waves)),*control,'.end']
        Path(f'{prefix}_tran{suffix}.spice').write_text('\n'.join(transient)+'\n')
    dc = [*common,*(f'V{p} {p} 0 0' for p in INPUTS),'.control',
          'set wr_singlescale','set numdgt=12','save '+nodes]
    for i in range(16):
        dc.extend(f'alter V{p} {v*VDD:g}' for p,v in zip(INPUTS,bits(i)))
        dc.extend(['op',f'let idx = {i}','setscale idx',f'wrdata {prefix}_dc.tsv {nodes}','set appendwrite'])
    dc.extend(['quit','.endc','.end'])
    Path(f'{prefix}_dc.spice').write_text('\n'.join(dc)+'\n')


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('mode',choices=('pre','post'))
    parser.add_argument('source',type=Path)
    args=parser.parse_args()
    generate(args.mode,args.source)
