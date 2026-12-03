"""Measure the LT interval from the exact CMP2 case-15 archived stimuli."""
from bisect import bisect_left
from pathlib import Path
import csv
import json

from evaluar import crossings, waveform

case, = (r for r in json.loads(Path('estimulos_CMP2_00.json').read_text()) if r['caso']==15)
assert (case['origen'],case['destino'])==(3,11)
t0=case['inicio_ps']
report={}
for phase in ('pre','post'):
    t,v=waveform(f'CMP2_{phase}_tran_00.tsv',('A1','A0','B1','B0'),('GT','EQ','LT','E1','E0'))
    lo,hi=bisect_left(t,t0),bisect_left(t,case['fin_ps']-100)
    (edge0,d0,_),(edge1,d1,_)=crossings(t,v['LT'],lo,hi)
    assert (d0,d1)==(0,1)
    width=edge1-edge0
    with open(f'CMP2_{phase}_glitches.csv') as stream:
        expected, = (float(row['ancho_ps']) for row in csv.DictReader(stream)
                     if row['caso']=='15' and row['senal']=='LT')
    assert abs(width-expected)<0.01,(phase,width,expected)
    report[phase]=dict(ancho_ps=width,delta_ps=width-expected,minimo_V=min(v['LT'][lo:hi]),
                       cruces_ps=[edge0-t0,edge1-t0])
Path('referencia_CMP2_lt.json').write_text(json.dumps(report,indent=2)+'\n')
print(report)
