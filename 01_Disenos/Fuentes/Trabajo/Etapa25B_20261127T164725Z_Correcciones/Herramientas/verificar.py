"""Coteja topología, tablas lógicas, paridad histórica y excursiones en transitorios."""
from bisect import bisect_left, bisect_right
import csv
from html import escape
from itertools import product
import json
import math
from pathlib import Path
import re
from struct import iter_unpack

UNIDAD = Path(__file__).resolve().parents[1]


def tabla(path):
    with Path(path).open(newline='') as f:
        return list(csv.DictReader(f))


def escribir(path, fields, rows):
    with path.open('w', newline='') as f:
        out = csv.writer(f)
        out.writerow(fields)
        out.writerows(rows)


class Ondas:
    def __init__(self, nombres, filas):
        self.canales = dict(zip(nombres, map(list, zip(*filas))))
        self.t = self.canales['time']
        assert all(b >= a for a,b in zip(self.t,self.t[1:]))

    def muestra(self, nombre, t):
        y = self.canales[nombre.lower()]
        i = bisect_left(self.t,t)
        if i == len(self.t) and t <= self.t[-1]+1e-16:
            return y[-1]
        assert i < len(self.t), (t, self.t[-1])
        if i == 0 or self.t[i] == t:
            return y[i]
        return y[i-1] + (y[i]-y[i-1])*(t-self.t[i-1])/(self.t[i]-self.t[i-1])

    def cruces(self, nombre, a, b, nivel=.9):
        y = self.canales[nombre.lower()]
        i0, i1 = bisect_left(self.t,a), bisect_right(self.t,b)
        t = [a] + self.t[i0:i1] + [b]
        v = [self.muestra(nombre,a)] + y[i0:i1] + [self.muestra(nombre,b)]
        return [(x+(z-x)*(nivel-p)/(q-p), int(q>=nivel))
                for x,z,p,q in zip(t,t[1:],v,v[1:]) if (p>=nivel)!=(q>=nivel)]

    @classmethod
    def raw(cls, p):
        head, data = p.read_bytes().split(b'Binary:\n',1)
        names = re.findall(rb'^\s+\d+\s+(\S+)\s+\S+\s*$', head, re.M)
        count = int(re.search(rb'^No\. Points:\s*(\d+)',head,re.M)[1])
        assert count>0 and len(data)==count*8*len(names), (p,count,len(names),len(data))
        return cls([n.decode() for n in names],iter_unpack('='+'d'*len(names),data))

    @classmethod
    def historico(cls, p):
        with Path(p).open() as f:
            return cls(f.readline().lower().split(),(tuple(map(float,l.split())) for l in f if l.strip()))


def tarjetas(path):
    return [line.split() for line in re.sub(r'\n\+\s*',' ', Path(path).read_text().lower()).splitlines()
            if line.strip() and not line.lstrip().startswith('*')]


def subcircuitos(cards):
    subs = {}
    current = None
    for c in cards:
        if c[0]=='.subckt':
            current = c[1]
            subs[current] = (c[2:], [])
        elif c[0]=='.ends':
            current = None
        elif current is not None:
            subs[current][1].append(c)
    return subs


def cotejar(net, m):
    nuevo, ref = map(tarjetas,(net,m['ref']))
    subs = subcircuitos(nuevo)
    assert subs == subcircuitos(ref), (net, m['ref'])
    assert [x for x in nuevo if x[0]=='.global'] == [x for x in ref if x[0]=='.global']
    assert ['xdut']+[p.lower() if p!='GND' else '0' for p in m['ports']]+[m['top'].lower()] in nuevo
    for p,(nombre,valor) in m['sources'].items():
        canonical = lambda s: re.sub(r'\s+', '', s.lower())
        card, = [c for c in nuevo if c[0]==nombre.lower()]
        assert card[1:3]==[p.lower(),'0'] and canonical(' '.join(card[3:]))==canonical(valor), p
    for p in m['outputs']:
        assert [f'c_{p.lower()}', p.lower(), '0', '10f'] in nuevo
    assert [m['supply'].lower(),'vdd','0','1.8'] in nuevo
    assert ['.tran',*m['tran'].lower().split()] in nuevo
    assert ['.temp','27'] in nuevo
    lib, = [c for c in nuevo if c[0]=='.lib']
    assert lib == ['.lib','/usr/local/share/pdk/sky130a/libs.tech/ngspice/sky130.lib.spice','tt']
    return subs


def bits(s):
    return tuple(int(b) for b in s)


def esperado(n, estado):
    if n==10:
        return (estado[estado[4]+2*estado[5]],)
    if n==11:
        index = 4*estado[0] + 2*estado[1] + estado[2]
        return tuple(int(j==index) for j in range(8))
    f = {3: lambda: not any(estado), 4: lambda: all(estado),
         5: lambda: any(estado), 7: lambda: estado[0]==estado[1],
         8: lambda: not all(estado), 9: lambda: not any(estado)}
    return (int(f[n]()),)


def muestras(n, m, pre):
    rows = tabla(m['tabpre'])
    if n in (3,4):
        return [(r['ventana'], float(r['t_ns']), (int(r['A']),int(r['B'])))
                for r in rows if r['fase']=='pre']
    if n in (5,7):
        return [(str(i),float(r['tiempo_ns']),bits(r['AB']))
                for i,r in enumerate(rows) if r['modo']=='pre' and r.get('carga_fF','10')=='10']
    if n in (8,9):
        return [(str(i), 10+20*i, tuple(round(pre.muestra(f'v({p})',(10+20*i)*1e-9)/1.8)
                                       for p in m['inputs'])) for i in range(25)]
    if n==10:
        return [(r['caso'],float(r['t_ns']),tuple(int(r[p]) for p in m['inputs'])) for r in rows]
    return [(r['caso']+'_'+fase,float(r[f'muestra_{fase}_ps'])*.001,bits(r[fase]))
            for r in rows for fase in ('origen','destino')]


def valido(bit,value,n):
    if n in (3,4,5):
        return 1.26<=value<=1.818 if bit else -.018<=value<=.54
    if n>=10:
        return 1.44<=value<=1.85 if bit else -.05<=value<=.36
    return value>=1.44 if bit else value<=.36


def funcion(n,m,run,onda,pre,post):
    results, states = [], set()
    prevname = 'y_final' if n in (8,9) else None
    postname = 'y_post' if n in (8,9) else None
    samples = muestras(n,m,pre)
    for key, ns, state in samples:
        t = ns*1e-9
        states.add(state)
        assert all(math.isclose(onda.muestra(f'v({p})',t),1.8*b,abs_tol=1e-8)
                   for p,b in zip(m['inputs'],state)), (n,key,state)
        for p,b in zip(m['outputs'],esperado(n,state)):
            name = f'v({p})'
            actual = onda.muestra(name,t)
            histpre = pre.muestra(f'v({prevname or p})',t)
            histpost = post.muestra(f'v({postname or p})',t)
            status = valido(b,actual,n) and valido(b,histpre,n) and valido(b,histpost,n)
            if n in (3,4,11):
                ventanas = (5,4) if n in (3,4) else (1,0)
                a,z = (ns-ventanas[0])*1e-9,(ns+ventanas[1])*1e-9
                i,j = bisect_left(onda.t,a),bisect_right(onda.t,z)
                values = [onda.muestra(name,a),onda.muestra(name,z),*onda.canales[name.lower()][i:j]]
                status &= valido(b,min(values),n) and valido(b,max(values),n)
            results.append((key,ns,''.join(map(str,state)),p,b,actual,histpre,histpost,
                            actual-histpre,actual-histpost,'PASS' if status else 'FAIL'))
    escribir(run/'comprobacion_transitoria.csv',
             ['caso','t_ns','entradas','salida','esperada','nuevo_V','historico_pre_V','historico_post_V',
              'delta_pre_V','delta_post_V','resultado'],results)
    assert all(r[-1]=='PASS' for r in results), (n,[r for r in results if r[-1]!='PASS'][:4])
    assert len(states)==2**len(m['inputs']), (n,len(states))
    return samples, results


def dc(n,m,run):
    base = Path(m['tabpre']).parent
    prefix = 'MUX4_' if n==10 else ''
    lookup = {}
    for fase in ('pre','post'):
        ref = tabla(base/f'{prefix}{fase}_tabla_dc.csv')
        lookup[fase] = {(tuple(int(r[p]) for p in m['inputs']) if n==10 else bits(r['ABC'])):
                        [float(r['Y_V'])] if n==10 else [float(r[p]) for p in m['outputs']] for r in ref}
    results = []
    for line in (run/'estados_dc.tsv').read_text().splitlines():
        idx,*vals = map(float,line.split())
        raw, vout = vals[:len(m['inputs'])], vals[len(m['inputs']):]
        estado = tuple(round(v/1.8) for v in raw)
        assert all(abs(v-b*1.8)<1e-9 for b,v in zip(estado,raw))
        for p,b,v,a,z in zip(m['outputs'],esperado(n,estado),vout,lookup['pre'][estado],lookup['post'][estado]):
            status = all(valido(b,k,n) for k in [v,a,z])
            results.append((int(idx),''.join(map(str,estado)),p,b,v,a,z,v-a,v-z,'PASS' if status else 'FAIL'))
    escribir(run/'comprobacion_dc.csv',
             ['caso','entradas','salida','esperada','nuevo_V','historico_pre_V','historico_post_V',
              'delta_pre_V','delta_post_V','resultado'],results)
    assert len(results)==2**len(m['inputs'])*len(m['outputs'])
    assert len({(r[1],r[2]) for r in results})==len(results) and all(r[-1]=='PASS' for r in results)
    return len(results)


def transiciones(n,m,run,onda,samples):
    rows, greatest = [], 0
    for (_,a,sa), (key,b,sb) in zip(samples,samples[1:]):
        x,z = a*1e-9,b*1e-9
        if sa == sb and n==11:
            continue
        ea,eb = esperado(n,sa),esperado(n,sb)
        onehot = []
        for p, ini, fin in zip(m['outputs'],ea,eb):
            cross = onda.cruces(f'v({p})',x,z)
            onehot.extend((t,(2*bit-1)) for t,bit in cross)
            if len(cross) > abs(fin-ini):
                width = max(((f-t)*1e12 for (t,_),(f,_) in zip(cross,cross[1:])),default=0)
                rows.append((key,p,a,b,len(cross),abs(fin-ini),width))
        if n==11 and onehot:
            active, last = 1, x
            spans = [0.,0.]
            for t,inc in sorted(onehot):
                if active!=1:
                    spans[int(active>1)] += (t-last)*1e12
                active += inc
                last = t
            greatest = max(greatest,*spans)
            rows.append((key,'one-hot',a,b,'','',f'cero={spans[0]:.3f} ps / múltiples={spans[1]:.3f} ps'))
    escribir(run/'transiciones.csv',['caso_final','salida','inicio_ns','fin_ns','cruces_0p9V','cruces_esperados',
             'intervalo_max_entre_cruces_ps_o_ventanas_one_hot'],rows)
    return sum(r[1]!='one-hot' for r in rows), greatest


def grafica(m,run,onda,pre,post):
    signals = m['inputs']+m['outputs']
    height = 87+51*len(signals)
    end = onda.t[-1]
    if m['top']=='DEC38':
        end = 65e-9
    elif m['top']=='MUX4':
        end = 132e-9
    if m['top'] in ('NAND4','NOR4'):
        end = 320e-9
    coords = lambda t,v,k: f'{81+t/end*890:.2f},{73+51*k+(1.8-v)*16:.2f}'
    body = ['<rect width="100%" height="100%" fill="#fff"/>',
            f'<text x="30" y="28" font-size="20">{escape(m["top"])} · transitorio TT, 1.8 V, 27 °C</text>',
            '<text x="30" y="50" font-size="12">Pre-layout Etapa 25B (azul) · post-layout histórico (naranja, salidas) · 10 fF por salida</text>']
    for k,p in enumerate(signals):
        body.append(f'<text x="32" y="{86+51*k}">{p}</text>')
        for v in (0,1.8):
            y = 73+51*k+(1.8-v)*16
            body.append(f'<path d="M81 {y} H971" stroke="#e2e8f0"/>')
        for data, signal, color in [(onda, f'v({p})','#0757a6'),
                                    *(([(post,'v(y_post)' if m['top'] in ('NAND4','NOR4') else f'v({p})','#db751e')] if p in m['outputs'] else []))]:
            xs = [i*end/3200 for i in range(3201)]
            ys = [data.muestra(signal,x) for x in xs]
            body.append(f'<polyline points="{" ".join(coords(x,y,k) for x,y in zip(xs,ys))}" fill="none" stroke="{color}" stroke-width="1.25" opacity=".83"/>')
    for i in range(7):
        t=end*i/6
        body.append(f'<text x="{81+890*i/6:.2f}" y="{height-12}" text-anchor="middle" font-size="11">{t*1e9:.1f}</text>')
    body.append(f'<text x="990" y="{height-12}" font-size="11">ns</text>')
    (run/'ondas.svg').write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="1040" height="{height}" font-family="sans-serif" font-size="14" fill="#18314b">\n'+'\n'.join(body)+'\n</svg>\n')


def main():
    references = json.loads((UNIDAD/'Registros/REFERENCIAS.json').read_text())
    summary = {}
    for number,m in references.items():
        n = int(number)
        run = sorted((UNIDAD/'Corridas').glob(f'{n:02d}_*'))[-1]
        net, = run.glob('TB_*.spice')
        run_log = (run/'comandos.log').read_text()
        assert 'código=0, log=ngspice.log' in run_log
        for log in run.glob('ngspice*.log'):
            assert not re.search(r'^\s*(error|warning|fatal|doAnalyses:)',log.read_text(),re.I|re.M), log
        subs = cotejar(net,m)
        onda, pre, post = Ondas.raw(run/'ondas.raw'), Ondas.historico(m['prewave']), Ondas.historico(m['postwave'])
        samples, results = funcion(n,m,run,onda,pre,post)
        glitches, onehot = transiciones(n,m,run,onda,samples)
        dccount = dc(n,m,run) if n>=10 else 0
        grafica(m,run,onda,pre,post)
        parts = []
        for cell,(pins,cards) in subs.items():
            for c in cards:
                if len(c)>5 and c[5].startswith('sky130_fd_pr__'):
                    parts.append((cell,c[0],*c[1:6],*[next(ch.split('=')[1] for ch in c[6:] if ch.startswith(k+'=')) for k in ('w','l')]))
        escribir(run/'mos_y_cuerpos.csv',['subcircuito','instancia','D','G','S','B','modelo','W_um','L_um'],parts)
        summary[number] = dict(corrida=run.relative_to(UNIDAD).as_posix(), subcircuitos=list(subs),
             mos_distintos=len(parts), pines=m['ports'], ventanas=len(samples), comparaciones=len(results),
             estados_distintos=len({r[2] for r in samples}), dc=dccount,
             dpre=max(abs(r[8]) for r in results), dpost=max(abs(r[9]) for r in results),
             frecuencia_muestras=len(onda.t), glitches=glitches, max_onehot_ps=onehot)
        print(number, summary[number], flush=True)
    (UNIDAD/'Registros/RESULTADOS.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2)+'\n')


if __name__=='__main__':
    main()
