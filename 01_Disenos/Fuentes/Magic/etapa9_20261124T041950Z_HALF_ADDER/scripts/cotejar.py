"""Compare a second run, allowing export dates and solver rounding."""
from collections import Counter
import csv
from itertools import zip_longest
import json
from pathlib import Path
import re
import struct
import sys


def gds(path):
    data=path.read_bytes()
    pos=0
    while pos<len(data):
        n,k,t=struct.unpack_from('>HBB',data,pos)
        assert n>=4 and pos+n<=len(data),path
        yield n,k,t,b'' if k in (1,5) else data[pos+4:pos+n]
        pos+=n


def spice(path):
    fixed,caps=[],Counter()
    for line in path.read_text().splitlines():
        if re.match(r'^C\d+ ',line):
            _,a,b,v=line.split()
            caps[tuple(sorted((a,b)))+(v,)]+=1
        else:
            fixed.append(line)
    return fixed,caps


def wave_delta(a,b):
    delta=[0.0]*6
    count=0
    with a.open() as fa,b.open() as fb:
        assert next(fa).split()==next(fb).split()
        for row_a,row_b in zip_longest(fa,fb):
            x,y=list(map(float,row_a.split())),list(map(float,row_b.split()))
            assert len(x)==len(y)==6
            delta=[max(m,abs(v-w)) for m,v,w in zip(delta,x,y)]
            count+=1
    assert count==64266 and max(delta[:3])<1e-15 and max(delta[3:5])<1e-8 and delta[5]<1e-10
    return count,dict(zip(('t_s','A_V','B_V','S_V','C_V','I_A'),delta))


def delay_delta(a,b):
    with a.open() as fa,b.open() as fb:
        ra,rb=csv.DictReader(fa),csv.DictReader(fb)
        assert ra.fieldnames==rb.fieldnames
        fields=ra.fieldnames
        max_delta=0.0
        count=0
        for x,y in zip_longest(ra,rb):
            assert all(x[k]==y[k] for k in fields[:4])
            max_delta=max(max_delta,*(abs(float(x[k])-float(y[k])) for k in fields[4:]))
            count+=1
    assert count==12 and max_delta<1e-6
    return max_delta


def compare(a,b):
    names=['HALF_ADDER.spice','HALF_ADDER_lvs.out','HA_pre_dc.tsv','HA_post_dc.tsv','HA_pre_tran.tsv',
           'TB_HALF_ADDER_tran.tsv','estimulos.csv','pre_glitches.csv','post_glitches.csv','resultados_pre_post.json']
    for name in names:
        assert (a/name).read_bytes()==(b/name).read_bytes(),name
    assert spice(a/'HALF_ADDER_parasitos.spice')==spice(b/'HALF_ADDER_parasitos.spice')
    rel=Path('fisico/HALF_ADDER.gds')
    records=list(gds(a/rel))
    assert records==list(gds(b/rel))
    rows,volt=wave_delta(a/'HA_post_tran.tsv',b/'HA_post_tran.tsv')
    t=delay_delta(a/'comparacion_retardos.csv',b/'comparacion_retardos.csv')
    return dict(referencia_DC_LVS_metricas_identicas=True,RC_equivalente=True,
                GDS_identico_salvo_fechas=True,registros_GDS=len(records),
                filas_post=rows,delta_max_post=volt,delta_max_medidas_ps=t)


if __name__=='__main__':
    print(json.dumps(compare(*(Path(s) for s in sys.argv[1:3])),indent=2))
