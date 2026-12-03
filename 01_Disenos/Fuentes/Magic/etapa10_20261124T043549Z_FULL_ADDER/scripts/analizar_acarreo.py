"""Extract the internal threshold crossings for the carry and Half Adder examples."""
from collections import Counter
import json

from evaluar import MID, SIGNALS, Trace, csv_read, read_tsv


def analysis():
    plan=csv_read('estimulos.csv')
    runs={}
    for phase in ('pre','post'):
        raw=read_tsv(f'FA_{phase}_tran.tsv',True)
        time=tuple(row[0]*1e12 for row in raw)
        traces=[Trace(time,tuple(v)) for v in zip(*(r[1:6]+r[7:] for r in raw))]
        cases={}
        for i in (54,65):
            row=plan[i]
            start,end=int(row['inicio_ps']),int(row['muestra_destino_ps'])
            cases[str(i)]={name:{
                'cruces_0p9_ps_relativos':[[x-start,b] for x,b in sig.crossings(start,end,MID)],
                'min_max_V':sig.bounds(start,end)
            } for name,sig in zip(SIGNALS,traces)}
        pulses=csv_read(f'{phase}_glitches.csv')
        counts=Counter(f"H{plan[int(row['caso'])]['hamming']}_{row['salida']}" for row in pulses)
        runs[phase]=dict(casos=cases,pulsos_por_distancia_y_salida=counts)
    return runs


if __name__=='__main__':
    print(json.dumps(analysis(),indent=2))
