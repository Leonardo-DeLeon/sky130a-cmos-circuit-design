"""Read a new execution of the archived 88-transition Full Adder bench."""
from bisect import bisect_left
import csv
from pathlib import Path

from evaluar import FA_SIGNALS, THRESHOLD, crossings, save_json, waveform

with open('estimulos.csv') as stream:
    case, = (x for x in csv.DictReader(stream) if x['origen']=='111' and x['destino']=='101')
assert case['caso']=='54'
start = int(case['inicio_ps'])
report = {}
for phase in ('pre','post'):
    times, voltages = waveform(f'FA_{phase}_tran.tsv',('A','B','Cin'),FA_SIGNALS,('i(vvdd)',))
    assert abs(times[-1] - 2112000) < 1e-3
    i,j = bisect_left(times,start),bisect_left(times,start+12000)
    traces = {p:[(t-start,direction) for t,direction,_ in crossings(times,v,i,j)]
              for p,v in voltages.items()}
    (t0,d0),(t1,d1) = traces['Cout']
    assert (d0,d1)==(0,1)
    key = [p for p in voltages['Cout'][i:j] if p < THRESHOLD]
    with open(f'historico_{phase}_glitches.csv') as stream:
        prev, = (x for x in csv.DictReader(stream) if x['caso']=='54' and x['salida']=='Cout')
    duration = t1-t0
    delta = duration-float(prev['ancho_ps'])
    assert abs(delta) < 0.01, (phase,duration,prev)
    report[phase] = dict(cruces=traces,ancho_ps=duration,min_V=min(key),delta_ps_historico=delta)
save_json('referencia_reproducida.json',report)
print(report)
