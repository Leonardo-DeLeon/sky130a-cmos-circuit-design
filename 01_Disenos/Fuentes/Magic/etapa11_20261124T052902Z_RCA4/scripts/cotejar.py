"""Compare independent electrical and physical runs, ignoring only GDSII dates."""
from collections import defaultdict
from decimal import Decimal
import csv
import hashlib
from itertools import zip_longest
import json
from pathlib import Path
import re
import struct
import sys


def sha(path):
    h = hashlib.sha256()
    with path.open('rb') as stream:
        for chunk in iter(lambda: stream.read(1024*1024), b''):
            h.update(chunk)
    return h.hexdigest()


def geometry(path):
    src = path.read_bytes()
    pos = 0
    while pos<len(src):
        n,kind,dtype = struct.unpack_from('>HBB',src,pos)
        assert n>=4 and pos+n<=len(src)
        payload = b'' if kind in (1,5) else src[pos+4:pos+n]
        yield n,kind,dtype,payload
        pos += n


def cap_table(path):
    rest, caps = [], defaultdict(list)
    for line in path.read_text().splitlines():
        if re.match(r'^C\d+ ',line):
            _,a,b,value = line.split()
            match = re.fullmatch(r'([+-]?(?:\d+(?:\.\d*)?|\.\d+)(?:e[+-]?\d+)?)([afpnum]?)',
                                 value, re.I)
            assert match, value
            scales = {'a':-3,'f':0,'p':3,'n':6,'u':9,'m':12,'':15}
            fF = Decimal(match[1]).scaleb(scales[match[2].lower()])
            caps[tuple(sorted((a,b)))].append(fF)
        else:
            rest.append(line)
    return rest,{k:sorted(v) for k,v in caps.items()}


def numeric_csv(a,b,cols):
    delta = {col:0.0 for col in cols}
    with a.open() as af,b.open() as bf:
        left,right = csv.DictReader(af),csv.DictReader(bf)
        assert left.fieldnames==right.fieldnames
        for x,y in zip_longest(left,right):
            assert x is not None and y is not None
            for k,v in x.items():
                w = y[k]
                if k in cols and v and w:
                    delta[k] = max(delta[k],abs(float(v)-float(w)))
                else:
                    assert v==w, (a.name,k,v,w)
    return delta


def waveform(a,b):
    if sha(a)==sha(b):
        return dict(identico=True)
    with a.open() as fa,b.open() as fb:
        header = next(fa).split()
        assert header == next(fb).split() and header[0]=='time'
        delta = [0.0]*len(header)
        n = 0
        for x,y in zip_longest(fa,fb):
            assert x is not None and y is not None
            left,right = list(map(float,x.split())),list(map(float,y.split()))
            assert len(left)==len(right)==len(header)
            delta = [max(z,abs(v-w)) for z,v,w in zip(delta,left,right)]
            n += 1
    error = dict(zip(header,delta))
    assert error['time'] < 1e-15 and max(delta[1:]) < 2e-5, error
    return dict(identico=False, muestras=n, delta_max=error)


def compare(a,b,inspect=False):
    for name in ('RCA4.spice','TB_RCA4.spice','RCA4_lvs.out','fisico/RCA4_lvs.spice',
                 'control_fisico.json','RCA4_pre_dc.tsv','RCA4_post_dc.tsv',
                 'FA_pre_tran.tsv','FA_post_tran.tsv','TB_RCA4_tran.tsv'):
        assert sha(a/name)==sha(b/name),name
    for name in sorted(p.name for p in a.glob('estimulos_*.json')):
        assert sha(a/name)==sha(b/name),name
    fixed_a,cap_a = cap_table(a/'RCA4_parasitos.spice')
    fixed_b,cap_b = cap_table(b/'RCA4_parasitos.spice')
    assert fixed_a==fixed_b and cap_a.keys()==cap_b.keys()
    assert all(len(cap_a[k])==len(cap_b[k]) for k in cap_a)
    errors = [abs(x-y) for k in cap_a for x,y in zip(cap_a[k],cap_b[k])]
    assert max(errors) <= Decimal('0.0001'), max(errors)
    gds = 'fisico/RCA4.gds'
    geo = list(geometry(a/gds))
    assert geo==list(geometry(b/gds))
    comparisons = {}
    waves = {}
    for mode in ('pre','post'):
        prefix = f'RCA4_{mode}'
        columns = {'medidas':('min_V','max_V','asentamiento_ps','retardo_ps'),
                   'cruces':('ps',),'glitches':('inicio_ps','fin_ps','ancho_ps','amplitud_V','extremo_V')}
        for suffix, cols in columns.items():
            name = f'{prefix}_{suffix}.csv'
            diffs = numeric_csv(a/name,b/name,cols)
            assert all(v < (0.01 if 'ps' in k else 2e-5) for k,v in diffs.items()), (name,diffs)
            comparisons[name] = diffs
        for batch in range(4):
            name = f'{prefix}_tran_{batch:02d}.tsv'
            waves[name] = waveform(a/name,b/name)
    klayout = None
    if inspect:
        def report(run):
            path, = sorted(run.glob('fisico/RCA4_klayout_aprobado.json'))
            doc = json.loads(path.read_text())
            assert doc.pop('sha256') == sha(run/gds)
            doc.pop('imagen')
            return doc
        klayout = report(a)==report(b)
        assert klayout
    return dict(artefactos_identicos=['RCA4.spice','TB_RCA4.spice','RCA4_lvs.out','RCA4_lvs.spice',
                                      'control_fisico.json','DC pre/post','referencia FA','banco Xschem','estímulos'],
                gds_sha_original=sha(a/gds),gds_sha_reproduccion=sha(b/gds),
                gds_registros=len(geo),gds_geometria_y_jerarquia_identicas=True,
                redondeos_cap_RC=sum(bool(x) for x in errors),delta_max_cap_RC_fF=float(max(errors)),
                diferencias_maximas_metricas=comparisons,ondas=waves,inventario_KLayout_identico=klayout)


if __name__=='__main__':
    a,b = map(Path,sys.argv[1:3])
    print(json.dumps(compare(a,b,'--klayout' in sys.argv[3:]),indent=2))
