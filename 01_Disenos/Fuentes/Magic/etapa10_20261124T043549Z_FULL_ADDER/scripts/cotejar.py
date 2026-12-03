"""Compare an independent run with the delivered Full Adder verification."""
from collections import defaultdict
from decimal import Decimal
import csv
from itertools import zip_longest
import json
from pathlib import Path
import re
import struct
import sys


def gds_geometry(file):
    data=file.read_bytes()
    pos=0
    while pos<len(data):
        size,kind,dtype=struct.unpack_from('>HBB',data,pos)
        assert size>=4 and pos+size<=len(data)
        yield size,kind,dtype,b'' if kind in (1,5) else data[pos+4:pos+size]
        pos+=size


def normalized_rc(file):
    fixed,caps=[],defaultdict(list)
    for line in file.read_text().splitlines():
        if re.match(r'^C\d+ ',line):
            _,a,b,value=line.split()
            assert value.endswith('f') or Decimal(value)==0, value
            caps[tuple(sorted((a,b)))].append(Decimal(value.rstrip('f')))
        else:
            fixed.append(line)
    return fixed,{k:sorted(v) for k,v in caps.items()}


def post_wave(a,b):
    diffs=[0.0]*10
    count=0
    with a.open() as fa,b.open() as fb:
        assert next(fa).split()==next(fb).split()
        for x,y in zip_longest(fa,fb):
            va,vb=list(map(float,x.split())),list(map(float,y.split()))
            assert len(va)==len(vb)==10
            diffs=[max(old,abs(v-w)) for old,v,w in zip(diffs,va,vb)]
            count+=1
    assert count==212486 and diffs[0]<1e-15 and max(diffs[1:6]+diffs[7:])<1e-5 and diffs[6]<1e-9, diffs
    return dict(zip(('tiempo_s','A_V','B_V','Cin_V','S_V','Cout_V','I_A','S1_V','C1_V','C2_V'),diffs))


def table_numeric(a,b,numcols):
    with a.open() as af,b.open() as bf:
        xx,yy=csv.DictReader(af),csv.DictReader(bf)
        assert xx.fieldnames==yy.fieldnames
        delta=0
        for x,y in zip_longest(xx,yy):
            assert x.keys()==y.keys()
            for k in x:
                if k in numcols:
                    delta=max(delta,abs(float(x[k])-float(y[k])))
                else:
                    assert x[k]==y[k], (k,x[k],y[k])
    assert delta<1e-3,(a,b,delta)
    return delta


def compare(first,second):
    for name in ('FULL_ADDER.spice','FULL_ADDER_lvs.out','FA_pre_dc.tsv','FA_post_dc.tsv',
                 'FA_pre_tran.tsv','TB_FULL_ADDER_tran.tsv','estimulos.csv'):
        assert (first/name).read_bytes()==(second/name).read_bytes(),name
    fixed_a,cap_a=normalized_rc(first/'FULL_ADDER_parasitos.spice')
    fixed_b,cap_b=normalized_rc(second/'FULL_ADDER_parasitos.spice')
    assert fixed_a==fixed_b and cap_a.keys()==cap_b.keys()
    assert all(len(cap_a[k])==len(cap_b[k]) for k in cap_a)
    errors=[abs(a-b) for k in cap_a for a,b in zip(cap_a[k],cap_b[k])]
    assert max(errors)<=Decimal('0.00001'), max(errors)
    path='fisico/FULL_ADDER.gds'
    original=list(gds_geometry(first/path))
    assert original==list(gds_geometry(second/path))
    delay_columns={f'{measure}_{side}' for measure in ('tpd_ps','transicion_20_80_ps') for side in ('pre','post','delta')}
    delay_discrepancy=table_numeric(first/'comparacion_retardos.csv',second/'comparacion_retardos.csv',delay_columns)
    pulse_delta={}
    for phase in ('pre','post'):
        for suffix in ('glitches','glitches_internos'):
            name=f'{phase}_{suffix}.csv'
            pulse_delta[name]=table_numeric(first/name,second/name,{'inicio_ps','fin_ps','ancho_ps','extremo_V'})
    return dict(referencia_DC_LVS_identicos=True,RC_equivalente=True,
                GDS_identico_salvo_fechas=True,registros_GDS=len(original),
                capacitores_con_redondeo=sum(bool(e) for e in errors),delta_max_cap_fF=float(max(errors)),
                diferencias_maximas_onda_post=post_wave(first/'FA_post_tran.tsv',second/'FA_post_tran.tsv'),
                diferencia_max_retardos_y_flancos_ps=delay_discrepancy,diferencia_max_pulsos=pulse_delta)


if __name__=='__main__':
    print(json.dumps(compare(*(Path(arg) for arg in sys.argv[1:3])),indent=2))
