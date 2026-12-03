"""Write equivalent electrical benches and define the test stimuli."""
import argparse
import csv
import io
from itertools import permutations
import os
from pathlib import Path
import re

INPUTS = ('A','B','Cin')
OUTPUTS = ('S','Cout')
INTERNALS = ('S1','C1','C2')
PORTS = (*INPUTS,*OUTPUTS,'VDD','GND')
VDD = 1.8
LOAD_FF = 10
EDGE_PS = 100
SKEW_PS = 120
STATE_PS = 12000
STEP_PS = 10
MODELS = Path(os.environ['PDK_ROOT'])/os.environ['PDK']/'libs.tech/ngspice/sky130.lib.spice'
VECTORS = 'v(A) v(B) v(Cin) v(S) v(Cout) i(VVDD)'
TRAN_VECTORS = VECTORS+' '+' '.join(f'v(xdut.{x.lower()})' for x in INTERNALS)


def bits(code):
    return tuple((code >> i) & 1 for i in (2,1,0))


def expected(code):
    total = sum(bits(code))
    return total & 1,total >> 1


def prep_stimuli():
    schedule = []
    for mode in ('alineado','desfasado'):
        for old,new in permutations(range(8),2):
            changed = [i for i,(a,b) in enumerate(zip(bits(old),bits(new))) if a!=b]
            if mode=='desfasado' and len(changed)<2:
                continue
            offsets = {j: rank*SKEW_PS if mode=='desfasado' else 0 for rank,j in enumerate(changed)}
            schedule.append((old,new,mode,offsets))
    points = [[(0,b)] for b in bits(schedule[0][0])]
    previous = bits(schedule[0][0])
    stream = io.StringIO()
    csvout = csv.writer(stream,lineterminator='\n')
    csvout.writerow(['caso','origen','destino','modo','hamming','inicio_ps',
                     'muestra_origen_ps','muestra_destino_ps','offset_A_ps','offset_B_ps','offset_Cin_ps'])
    for i,(old,new,mode,offsets) in enumerate(schedule):
        reset = i*2*STATE_PS
        t = reset+STATE_PS
        csvout.writerow([i,f'{old:03b}',f'{new:03b}',mode,len(offsets),t,t-1000,t+STATE_PS-1000,
                         *(offsets.get(j,'') for j in range(3))])
        start,finish = bits(old),bits(new)
        for j,trace in enumerate(points):
            if previous[j]!=start[j]:
                trace.extend([(reset,previous[j]),(reset+EDGE_PS,start[j])])
            if j in offsets:
                edge = t+offsets[j]
                trace.extend([(edge,start[j]),(edge+EDGE_PS,finish[j])])
        previous = finish
    return stream.getvalue(),points,len(schedule)*2*STATE_PS


def pwl(points):
    segments = [' '.join(f'{t}p {v*VDD:g}' for t,v in points[i:i+12])
                for i in range(0,len(points),12)]
    return 'PWL('+'\n+ '.join(segments)+')'


def tran_control(stop, data):
    return ['.control','set wr_singlescale','set numdgt=12','set wr_vecnames',
            f'tran {STEP_PS}p {stop}p 0 {STEP_PS}p',f'wrdata {data} {TRAN_VECTORS}','quit','.endc']


def generate(phase, source):
    prefix = f'FA_{phase}'
    netlist = source.read_text()
    top = re.search(r'^\.subckt (FULL_ADDER(?:_RC)?) (.+)$',netlist,re.I|re.M)
    pins = top[2].upper().split() if top else []
    if sorted(pins)!=sorted(x.upper() for x in PORTS):
        raise ValueError(f'{source}: interfaz inesperada {pins}')
    Path(f'{prefix}.inc').write_text(re.sub(r'(?mi)^\.end\s*$','',netlist))
    common = [f'Full Adder {phase}, 10 fF por salida',
              f'.lib "{MODELS}" tt','.temp 27',f'.include {prefix}.inc','VVDD VDD 0 1.8',
              f'xDUT {" ".join("0" if p=="GND" else p for p in pins)} {top[1]}',
              'CLS S 0 10f','CLCout Cout 0 10f']
    dc = [*common,*(f'V{pin} {pin} 0 0' for pin in INPUTS),'.control','set wr_singlescale','set numdgt=12']
    for i in range(8):
        dc.extend(f'alter V{p} {val*VDD:g}' for p,val in zip(INPUTS,bits(i)))
        dc.extend(['op',f'let idx = {i}','setscale idx',f'wrdata {prefix}_dc.tsv {VECTORS}','set appendwrite'])
    dc.extend(['quit','.endc','.end'])
    Path(f'{prefix}_dc.spice').write_text('\n'.join(dc)+'\n')
    stim,points,stop = prep_stimuli()
    table = Path('estimulos.csv')
    if phase=='pre':
        table.write_text(stim)
    elif table.read_text()!=stim:
        raise ValueError('Los dos bancos deben usar los mismos estímulos.')
    dynamic = [*common,*(f'V{pin} {pin} 0 {pwl(w)}' for pin,w in zip(INPUTS,points)),
               *tran_control(stop,f'{prefix}_tran.tsv'),'.end']
    Path(f'{prefix}_tran.spice').write_text('\n'.join(dynamic)+'\n')


if __name__=='__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('phase',choices=['pre','post'])
    parser.add_argument('source',type=Path)
    args = parser.parse_args()
    generate(args.phase,args.source)
