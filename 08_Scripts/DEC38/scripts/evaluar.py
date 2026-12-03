"""Score one-hot levels and measure excursions during all switching tests."""
import argparse
from bisect import bisect_left, bisect_right
from collections import Counter
import csv
from dataclasses import dataclass
import json
from pathlib import Path

from banco import INPUTS, OUTPUTS, SUPPLY, bits

LOW, MID, HIGH = 0.2*SUPPLY, 0.5*SUPPLY, 0.8*SUPPLY
V_MIN, V_MAX = -0.05, SUPPLY+0.05


def write_csv(path, fields, rows):
    with Path(path).open('w', newline='') as file:
        writer = csv.DictWriter(file, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)


def read_wave(path, skip_header=False):
    with Path(path).open() as file:
        if skip_header:
            next(file)
        return [tuple(map(float,line.split())) for line in file if line.strip()]


@dataclass
class Trace:
    time: tuple
    volt: tuple

    def value(self, t):
        i = bisect_left(self.time,t)
        if i < len(self.time) and self.time[i] == t:
            return self.volt[i]
        if i == 0 or i == len(self.time):
            raise ValueError(f'Muestra fuera del dominio de la onda: {t} ps')
        t1,t2 = self.time[i-1:i+1]
        v1,v2 = self.volt[i-1:i+1]
        return v1+(v2-v1)*(t-t1)/(t2-t1)

    def points(self, first, last):
        lo,hi = bisect_right(self.time,first),bisect_left(self.time,last)
        return [(first,self.value(first)), *zip(self.time[lo:hi],self.volt[lo:hi]), (last,self.value(last))]

    def above(self, first, last, threshold):
        spans = []
        x0,y0 = first,self.value(first)
        high_start = first if y0 >= threshold else None
        for x,y in self.points(first,last)[1:]:
            if (y0 >= threshold) != (y >= threshold):
                t = x0+(x-x0)*(threshold-y0)/(y-y0)
                if y >= threshold:
                    high_start = t
                else:
                    spans.append((high_start,t))
                    high_start = None
            x0,y0 = x,y
        if high_start is not None:
            spans.append((high_start,last))
        return [(a,b) for a,b in spans if b > a]

    def bounds(self, first, last):
        values = [v for _,v in self.points(first,last)]
        return min(values),max(values)


def dc_check(phase, path):
    result = []
    source = read_wave(path)
    if [row[0] for row in source] != list(range(8)):
        raise ValueError(f'{phase}: faltan casos DC')
    for idx,a,b,c,*data in source:
        expected = int(idx)
        if tuple(round(v,9) for v in (a,b,c)) != tuple(b*SUPPLY for b in bits(expected)):
            raise ValueError(f'{phase}: nivel de entrada DC inesperado en {idx}')
        y, current = data[:8], data[8]
        checks = [HIGH <= v <= V_MAX if j==expected else V_MIN <= v <= LOW for j,v in enumerate(y)]
        result.append(dict(ABC=f'{expected:03b}',seleccion=f'Y{expected}',**dict(zip(OUTPUTS,y)),
                           I_VDD_A=-current, salidas_correctas=sum(checks), cumple=all(checks)))
    write_csv(f'{phase}_tabla_dc.csv',list(result[0]),result)
    return result


def stable(traces, selected, sample):
    samples = [tr.value(sample) for tr in traces]
    limits = [tr.bounds(sample-1000,sample) for tr in traces]
    passes = all(HIGH <= lo and hi <= V_MAX if i==selected else V_MIN <= lo and hi <= LOW
                 for i,(lo,hi) in enumerate(limits))
    return samples, passes


def analyze_switch(row, inputs, traces):
    index = int(row['caso'])
    origin,dest = (int(row[k],2) for k in ('origen','destino'))
    t0,src_time,stop = (int(row[k]) for k in ('inicio_ps','muestra_origen_ps','muestra_destino_ps'))
    for t, code in [(src_time,origin),(stop,dest)]:
        expected = tuple(b*SUPPLY for b in bits(code))
        if any(abs(x.value(t)-y)>1e-6 for x,y in zip(inputs,expected)):
            raise ValueError(f'Caso {index}: se aplicó un código distinto en {t} ps')
    origin_levels, ok_src = stable(traces,origin,src_time)
    target_levels, ok_dest = stable(traces,dest,stop)
    segments = [tr.above(t0,stop,MID) for tr in traces]
    pulse_rows = []
    for i,spans in enumerate(segments):
        unexpected = spans[1:] if i==origin else spans[:-1] if i==dest else spans
        typ = 'reactivacion_origen' if i==origin else 'pulso_destino' if i==dest else 'ajena_a_extremos'
        for a,b in unexpected:
            pulse_rows.append(dict(caso=index,origen=row['origen'],destino=row['destino'],modo=row['modo'],
                                   hamming=int(row['hamming']),salida=OUTPUTS[i],tipo=typ,
                                   inicio_rel_ps=a-t0,fin_rel_ps=b-t0,ancho_ps=b-a,pico_V=traces[i].bounds(a,b)[1]))
    boundaries = sorted({t0,stop,*[t for seg in segments for span in seg for t in span]})
    windows = []
    for a,b in zip(boundaries,boundaries[1:]):
        mid = (a+b)/2
        active = [OUTPUTS[i] for i,seg in enumerate(segments) if any(start<=mid<end for start,end in seg)]
        if len(active)!=1:
            windows.append(dict(caso=index,origen=row['origen'],destino=row['destino'],modo=row['modo'],
                                hamming=int(row['hamming']),tipo='multi-hot' if active else 'zero-hot',
                                salidas=' '.join(active),inicio_rel_ps=a-t0,fin_rel_ps=b-t0,ancho_ps=b-a))
    confirmed = bool(segments[origin] and segments[dest] and segments[origin][0][0]==t0 and segments[dest][-1][1]==stop)
    settles = []
    for i,tr in enumerate(traces):
        spans = tr.above(t0,stop,HIGH if i==dest else LOW)
        if i==dest:
            settles.append(spans[-1][0] if spans and spans[-1][1]==stop else stop)
        elif spans:
            settles.append(spans[-1][1])
    first_fall = segments[origin][0][1]-t0 if confirmed else None
    final_rise = segments[dest][-1][0]-t0 if confirmed else None
    stray = [x for x in pulse_rows if x['tipo']=='ajena_a_extremos']
    result = {**row,'cumple_origen':ok_src,'cumple_destino':ok_dest,'cruces_confirmados':confirmed,
              **{f'{p}_origen_V': v for p,v in zip(OUTPUTS,origin_levels)},
              **{f'{p}_destino_V': v for p,v in zip(OUTPUTS,target_levels)},
              'caida_origen_50_ps':first_fall,'subida_final_50_ps':final_rise,
              'asentamiento_20_80_ps':max(settles)-t0,
              'pulsos_ajenos':len(stray),'pico_ajeno_V':max(tr.bounds(t0,stop)[1] for i,tr in enumerate(traces) if i not in (origin,dest)),
              'ancho_ajeno_max_ps':max([0,*[p['ancho_ps'] for p in stray]]),
              'zero_hot_total_ps':sum(w['ancho_ps'] for w in windows if w['tipo']=='zero-hot'),
              'multi_hot_total_ps':sum(w['ancho_ps'] for w in windows if w['tipo']=='multi-hot')}
    return result,pulse_rows,windows


PULSE_FIELDS = ['caso','origen','destino','modo','hamming','salida','tipo','inicio_rel_ps','fin_rel_ps','ancho_ps','pico_V']
WINDOW_FIELDS = ['caso','origen','destino','modo','hamming','tipo','salidas','inicio_rel_ps','fin_rel_ps','ancho_ps']


def evaluate(phase, plan):
    dc = dc_check(phase, f'DEC38_{phase}_dc.tsv')
    raw = read_wave(f'DEC38_{phase}_tran.tsv',True)
    time = tuple(r[0]*1e12 for r in raw)
    if len(time)<2 or not all(a<b for a,b in zip(time,time[1:])):
        raise ValueError(f'{phase}: vector de tiempo inválido')
    vectors = [Trace(time,tuple(col)) for col in zip(*(r[1:-1] for r in raw))]
    del raw
    entries,pulses,windows = [],[],[]
    for row in plan:
        entry, pp, ww = analyze_switch(row,vectors[:3],vectors[3:])
        entries.append(entry)
        pulses.extend(pp)
        windows.extend(ww)
    write_csv(f'{phase}_tabla_tran.csv',list(entries[0]),entries)
    write_csv(f'{phase}_glitches.csv',PULSE_FIELDS,pulses)
    write_csv(f'{phase}_ventanas_onehot.csv',WINDOW_FIELDS,windows)
    stray = [p for p in pulses if p['tipo']=='ajena_a_extremos']
    grouped = {}
    for mode, hamming in ((m,h) for m,hh in [('alineado',(1,2,3)),('desfasado',(2,3))] for h in hh):
        cases = [r for r in entries if r['modo']==mode and int(r['hamming'])==hamming]
        grouped[f'{mode}_{hamming}_bits'] = {
            'casos':len(cases),
            'casos_con_salidas_ajenas':sum(r['pulsos_ajenos']>0 for r in cases),
            'pulsos_ajenos':sum(r['pulsos_ajenos'] for r in cases),
            'ancho_ajeno_max_ps':max(r['ancho_ajeno_max_ps'] for r in cases),
            'casos_zero_hot':sum(r['zero_hot_total_ps']>0 for r in cases),
            'casos_multi_hot':sum(r['multi_hot_total_ps']>0 for r in cases),
        }
    summary = dict(dc_casos=len(dc),dc_correctos=sum(r['cumple'] for r in dc),
                   dc_salidas_correctas=sum(r['salidas_correctas'] for r in dc),
                   vol_max_V=max(r[p] for r in dc for p in OUTPUTS if p!=r['seleccion']),
                   voh_min_V=min(r[r['seleccion']] for r in dc),
                   dc_corriente_max_A=max(r['I_VDD_A'] for r in dc),
                   casos_tran=len(entries),transiciones_correctas=sum(r['cumple_origen'] and r['cumple_destino'] and r['cruces_confirmados'] for r in entries),
                   asentamiento_max_ps=max(r['asentamiento_20_80_ps'] for r in entries),
                   peor_asentamiento=max(entries,key=lambda r:r['asentamiento_20_80_ps'])['caso'],
                   pico_ajeno_max_V=max(r['pico_ajeno_V'] for r in entries),
                   pulsos=dict(Counter(p['tipo'] for p in pulses)),
                   pulso_ajeno_mas_ancho=max(stray,key=lambda p:p['ancho_ps'],default=None),
                   ventanas_max_ps={kind:max([0,*[w['ancho_ps'] for w in windows if w['tipo']==kind]]) for kind in ('multi-hot','zero-hot')},
                   por_modo=grouped)
    return summary, vectors, entries


def plot(path, plan, all_data):
    t0 = int(plan['inicio_ps'])
    case_id = int(plan['caso'])
    settle = max(data[2][case_id]['asentamiento_20_80_ps'] for data in all_data.values())
    left,right = t0-250,t0+max(900,500*((int(settle)+699)//500))
    x0,span,rh = 100,1060,52
    height = 104+11*rh
    xpos = lambda t: x0+span*(t-left)/(right-left)
    title = f"{plan['origen']} → {plan['destino']} ({plan['modo']}) · caso {case_id}"
    body = [f'<svg xmlns="http://www.w3.org/2000/svg" width="1210" height="{height}" viewBox="0 0 1210 {height}">',
            '<rect width="100%" height="100%" fill="white"/>',
            '<g font-family="sans-serif" font-size="13" fill="#243249">',
            f'<text x="{x0}" y="24" font-size="20">DEC38 · {title}</text>',
            f'<text x="{x0}" y="48" fill="#174c9a">pre-layout</text>',
            f'<text x="{x0+112}" y="48" fill="#c33324">post-layout</text>',
            f'<text x="{x0+243}" y="48">Trazo de referencia a 0.9 V</text>']
    for i,pin in enumerate((*INPUTS,*OUTPUTS)):
        y = 66+i*rh
        body.extend([f'<text x="18" y="{y+20}" font-weight="bold">{pin}</text>',
                     f'<text x="62" y="{y+7}">1.8</text>',f'<text x="74" y="{y+39}">0</text>',
                     f'<path d="M{x0} {y} h{span} M{x0} {y+38} h{span}" stroke="#cbd7e3"/>',
                     f'<path d="M{x0} {y+19} h{span}" stroke="#bbc4cc" stroke-dasharray="3 4"/>'])
        for t in range(t0,right+1,250):
            x = xpos(t)
            body.append(f'<path d="M{x:.2f} {y} v38" stroke="#d8e0e8"/>')
            if i==10:
                body.append(f'<text x="{x:.2f}" y="{y+55}" text-anchor="middle">{t-t0}</text>')
        for phase,(_,vectors,_) in all_data.items():
            if i<3 and phase!='pre':
                continue
            pts = ' '.join(f'{xpos(t):.2f},{y+38*(1-v/SUPPLY):.2f}' for t,v in vectors[i].points(left,right))
            attr = 'stroke="#174c9a"' if phase=='pre' else 'stroke="#c33324" stroke-dasharray="4 2"'
            body.append(f'<polyline points="{pts}" fill="none" {attr} stroke-width="1.6"/>')
    body.append(f'<text x="1130" y="{height-10}" text-anchor="end">Tiempo relativo (ps)</text></g></svg>')
    Path(path).write_text('\n'.join(body))


def main(post):
    plan = list(csv.DictReader(Path('estimulos.csv').read_text().splitlines()))
    modes = Counter((r['modo'],int(r['hamming'])) for r in plan)
    assert modes=={('alineado',1):24,('alineado',2):24,('alineado',3):8,('desfasado',2):24,('desfasado',3):8}
    all_data = {phase:evaluate(phase,plan) for phase in ('pre','post') if phase=='pre' or post}
    report = {phase:row[0] for phase,row in all_data.items()}
    dest = 'resultados_pre_post.json' if post else 'resultados_pre.json'
    Path(dest).write_text(json.dumps(report,indent=2,ensure_ascii=False)+'\n')
    print(json.dumps(report,indent=2,ensure_ascii=False))
    if post:
        fields = ['caida_origen_50_ps','subida_final_50_ps','asentamiento_20_80_ps','ancho_ajeno_max_ps','zero_hot_total_ps','multi_hot_total_ps']
        comparison = []
        for a,b in zip(all_data['pre'][2],all_data['post'][2]):
            case = {k:a[k] for k in ('caso','origen','destino','modo','hamming')}
            for key in fields:
                case[f'{key}_pre'],case[f'{key}_post'] = a[key],b[key]
                case[f'{key}_delta'] = b[key]-a[key] if a[key] is not None and b[key] is not None else None
            comparison.append(case)
        write_csv('comparacion_tran.csv',list(comparison[0]),comparison)
        pre_dc = list(csv.DictReader(Path('pre_tabla_dc.csv').read_text().splitlines()))
        post_dc = list(csv.DictReader(Path('post_tabla_dc.csv').read_text().splitlines()))
        dc_compare = [dict(ABC=a['ABC'],salida=p,pre_V=a[p],post_V=b[p],
                           delta_V=float(b[p])-float(a[p])) for a,b in zip(pre_dc,post_dc) for p in OUTPUTS]
        write_csv('comparacion_dc.csv',list(dc_compare[0]),dc_compare)
        row = next(r for r in plan if r['origen']=='000' and r['destino']=='111' and r['modo']=='alineado')
        plot('transicion_000_111.svg',row,all_data)
        zero_hot_cases = (e for data in all_data.values() for e in data[2])
        zero_hot = max(zero_hot_cases,key=lambda e:e['zero_hot_total_ps'])
        plot('ventana_zero_hot_max.svg',plan[int(zero_hot['caso'])],all_data)
        worst = max((d['pulso_ajeno_mas_ancho'] for d in report.values() if d['pulso_ajeno_mas_ancho']),
                    key=lambda p:p['ancho_ps'],default=None)
        if worst is not None:
            plot('glitch_mas_ancho.svg',plan[worst['caso']],all_data)
    assert all(d['dc_casos']==d['dc_correctos']==8 and d['dc_salidas_correctas']==64 and
               d['casos_tran']==d['transiciones_correctas']==88 for d in report.values())


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--post',action='store_true')
    main(parser.parse_args().post)
