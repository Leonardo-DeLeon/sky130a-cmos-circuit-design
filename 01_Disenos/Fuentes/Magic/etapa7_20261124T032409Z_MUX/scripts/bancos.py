"""Create equivalent DC and transient Ngspice decks for either netlist."""
import argparse
import csv
import io
import os
import re
from pathlib import Path

VDD = 1.8
SLOT_NS = 12
EDGE_NS = 0.15
LOAD_FF = 10
PORTS = {'MUX2': ('D0', 'D1', 'S'), 'MUX4': ('D0', 'D1', 'D2', 'D3', 'S0', 'S1')}
MODELS = Path(os.environ['PDK_ROOT']) / os.environ['PDK'] / 'libs.tech/ngspice/sky130.lib.spice'


def bits(n, count):
    return tuple((n >> bit) & 1 for bit in range(count))


def expected(case):
    count = 2 if len(case) == 3 else 4
    selection = sum(value << bit for bit, value in enumerate(case[count:]))
    return selection, case[selection]


def transient_cases(cell):
    n = len(PORTS[cell])
    ndata = 2 if cell == 'MUX2' else 4
    for i in range(2**n):
        yield 'gray', bits(i ^ (i >> 1), n)
    for d in range(ndata):
        selection = bits(d, n - ndata)
        baseline = [0] * ndata
        yield 'dato', (*baseline, *selection)
        baseline[d] = 1
        yield 'dato', (*baseline, *selection)
        baseline[d] = 0
        yield 'dato', (*baseline, *selection)
    selectors = (0, 1, 3, 2, 0) if ndata == 4 else (0, 1, 0)
    values = (0, 1, 1, 0) if ndata == 4 else (0, 1)
    for i in selectors:
        yield 'selector', (*values, *bits(i, n - ndata))


def write_deck(cell, phase, source):
    pins = PORTS[cell]
    ordered_ports = (*pins, 'Y', 'VDD', 'GND')
    deckname = f'{cell}_{phase}'
    circuit = source.read_text()
    top = re.search(rf'^\.subckt ({cell}(?:_RC)?) (.+)$', circuit, re.M | re.I)
    interface = top[2].upper().split() if top else []
    if sorted(interface) != sorted(ordered_ports):
        raise ValueError(f'{source}: unexpected interface {interface}')
    circuit = re.sub(r'(?mi)^\.end\s*$', '', circuit)
    Path(f'{deckname}.inc').write_text(circuit)
    nodes = ['0' if port == 'GND' else port for port in interface]
    common = [
        f'{deckname} | TT, VDD={VDD}, 27 C, CL={LOAD_FF} fF',
        f'.lib "{MODELS}" tt',
        '.temp 27',
        f'.include {deckname}.inc',
        f'Vsupply VDD 0 {VDD}',
        f'Xdut {" ".join(nodes)} {top[1]}',
        f'Cload Y 0 {LOAD_FF}f',
    ]
    vectors = ' '.join(f'v({p})' for p in (*pins, 'Y')) + ' i(Vsupply)'
    start_control = ['.control', 'set wr_singlescale', 'set numdgt=12']
    dc = [*common, *(f'V{p} {p} 0 0' for p in pins), *start_control]
    for i in range(2**len(pins)):
        case = bits(i, len(pins))
        dc.extend(f'alter V{p} {voltage * VDD:g}' for p, voltage in zip(pins, case))
        dc.extend(['op', f'let case_index = {i}', 'setscale case_index',
                   f'wrdata {deckname}_dc.tsv {vectors}', 'set appendwrite'])
    dc.extend(['quit', '.endc', '.end'])
    Path(f'{deckname}_dc.spice').write_text('\n'.join(dc) + '\n')
    cases = list(transient_cases(cell))
    stimulus_path = Path(f'{cell}_estimulos.csv')
    csv_text = io.StringIO()
    writer = csv.writer(csv_text, lineterminator='\n')
    writer.writerow(['caso', 'serie', 'inicio_ns', 'muestra_ns', *pins, 'seleccion', 'esperado'])
    for i, (series, case) in enumerate(cases):
        writer.writerow([i, series, i*SLOT_NS, (i+1)*SLOT_NS-1, *case, *expected(case)])
    if phase == 'pre':
        stimulus_path.write_text(csv_text.getvalue())
    elif stimulus_path.read_text() != csv_text.getvalue():
        raise ValueError(f'{stimulus_path}: los estimulos cambiaron entre pre y post-layout')
    tran = list(common)
    for bit, pin in enumerate(pins):
        previous = cases[0][1][bit]
        tran.append(f'V{pin} {pin} 0 PWL(0 {previous * VDD:g}')
        for i, (_, case) in enumerate(cases[1:], 1):
            value = case[bit]
            if value != previous:
                tran.append(f'+ {i*SLOT_NS}n {previous*VDD:g} {i*SLOT_NS+EDGE_NS:.2f}n {value*VDD:g}')
                previous = value
        tran.append('+)')
    tran.extend([*start_control, 'set wr_vecnames',
                 f'tran 20p {len(cases)*SLOT_NS}n 0 20p',
                 f'wrdata {deckname}_tran.tsv {vectors}', 'quit', '.endc', '.end'])
    Path(f'{deckname}_tran.spice').write_text('\n'.join(tran) + '\n')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('cell', choices=PORTS)
    parser.add_argument('phase', choices=['pre', 'post'])
    parser.add_argument('source', type=Path)
    args = parser.parse_args()
    write_deck(args.cell, args.phase, args.source)
