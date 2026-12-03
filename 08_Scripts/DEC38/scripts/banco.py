"""Build nominal Ngspice benches and the coverage schedule."""
import argparse
import csv
import io
from itertools import permutations
import os
from pathlib import Path
import re

INPUTS = ('A','B','C')
OUTPUTS = tuple(f'Y{i}' for i in range(8))
PORTS = (*INPUTS, *OUTPUTS, 'VDD','GND')
SUPPLY = 1.8
LOAD_FF = 10
EDGE_PS = 150
SKEW_PS = 100
STATE_PS = 8000
STEP_PS = 10


def bits(code):
    return tuple((code >> bit) & 1 for bit in (2,1,0))


def tests():
    for mode in ('alineado','desfasado'):
        for start,end in permutations(range(8),2):
            changed = tuple(pin for pin,(a,b) in enumerate(zip(bits(start),bits(end))) if a!=b)
            if mode == 'desfasado' and len(changed)<2:
                continue
            offsets = {pin: rank*SKEW_PS if mode=='desfasado' else 0 for rank,pin in enumerate(changed)}
            yield start,end,mode,offsets


def generate(phase, src):
    deck = f'DEC38_{phase}'
    circuit = src.read_text()
    top = re.search(r'^\.subckt (DEC38(?:_RC)?) ([^\n]+)$', circuit, re.M|re.I)
    pins = top[2].upper().split() if top else []
    if sorted(pins) != sorted(PORTS):
        raise ValueError(f'Interfaz inesperada en {src}: {pins}')
    Path(f'{deck}.inc').write_text(re.sub(r'(?mi)^\.end\s*$', '', circuit))
    lib = Path(os.environ['PDK_ROOT'])/os.environ['PDK']/'libs.tech/ngspice/sky130.lib.spice'
    common = [f'DEC38 {phase}: TT 1.8 V 27 C 10 fF por salida', f'.lib "{lib}" tt',
              '.temp 27', f'.include {deck}.inc', f'VDDsrc VDD 0 {SUPPLY}',
              f'Xdut {" ".join("0" if p=="GND" else p for p in pins)} {top[1]}',
              *(f'Cl{i} {p} 0 {LOAD_FF}f' for i,p in enumerate(OUTPUTS))]
    ctrl = ['.control','set wr_singlescale','set numdgt=12']
    vectors = ' '.join(f'v({p})' for p in (*INPUTS,*OUTPUTS))+' i(VDDsrc)'
    dc = [*common,*(f'V{p} {p} 0 0' for p in INPUTS),*ctrl]
    for i in range(8):
        dc.extend(f'alter V{p} {b*SUPPLY:g}' for p,b in zip(INPUTS,bits(i)))
        dc.extend(['op',f'let idx = {i}','setscale idx',f'wrdata {deck}_dc.tsv {vectors}','set appendwrite'])
    dc.extend(['quit','.endc','.end'])
    Path(f'{deck}_dc.spice').write_text('\n'.join(dc)+'\n')
    plan = list(tests())
    stim = io.StringIO()
    wr = csv.writer(stim,lineterminator='\n')
    wr.writerow(['caso','origen','destino','modo','hamming','inicio_ps','muestra_origen_ps','muestra_destino_ps',
                 'offset_A_ps','offset_B_ps','offset_C_ps'])
    points = [[(0,b)] for b in bits(plan[0][0])]
    previous = bits(plan[0][0])
    for i,(start,end,mode,offsets) in enumerate(plan):
        reset = i*2*STATE_PS
        change = reset+STATE_PS
        wr.writerow([i,f'{start:03b}',f'{end:03b}',mode,len(offsets),change,change-1000,
                     change+STATE_PS-1000,*(offsets.get(j,'') for j in range(3))])
        start_bits,end_bits = bits(start),bits(end)
        for j,wave in enumerate(points):
            if previous[j] != start_bits[j]:
                wave.extend([(reset,previous[j]),(reset+EDGE_PS,start_bits[j])])
            if j in offsets:
                t = change+offsets[j]
                wave.extend([(t,start_bits[j]),(t+EDGE_PS,end_bits[j])])
        previous = end_bits
    stimulus = Path('estimulos.csv')
    if phase == 'pre':
        stimulus.write_text(stim.getvalue())
    elif stimulus.read_text() != stim.getvalue():
        raise ValueError('El banco post-layout debe aplicar el mismo plan de estímulos.')
    tran = list(common)
    for pin,wave in zip(INPUTS,points):
        tran.append(f'V{pin} {pin} 0 PWL(')
        tran.extend(f'+ {t}p {b*SUPPLY:g}' for t,b in wave)
        tran.append('+)')
    tran.extend([*ctrl,'set wr_vecnames',f'tran {STEP_PS}p {len(plan)*2*STATE_PS}p 0 {STEP_PS}p',
                 f'wrdata {deck}_tran.tsv {vectors}', 'quit','.endc','.end'])
    Path(f'{deck}_tran.spice').write_text('\n'.join(tran)+'\n')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('phase',choices=['pre','post'])
    parser.add_argument('netlist',type=Path)
    args=parser.parse_args()
    generate(args.phase,args.netlist)
