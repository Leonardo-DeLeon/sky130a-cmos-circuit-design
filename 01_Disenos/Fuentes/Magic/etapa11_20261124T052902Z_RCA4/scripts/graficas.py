"""Export standalone SVG waveforms and pre/post pulse comparisons."""
from bisect import bisect_left, bisect_right
from collections import defaultdict
import csv
from html import escape
from pathlib import Path
import json

from banco import BATCH_COUNT, BATCH_PS, INPUTS
from evaluar import FA_SIGNALS, RCA_SIGNALS, batch_waveform, save_csv, waveform

COLORS = {'pre':'#1965ac','post':'#ab421d'}


def rows(path):
    with open(path) as f:
        return list(csv.DictReader(f))


def paired_pulses(prefix):
    order = defaultdict(lambda: defaultdict(list))
    for phase in ('pre','post'):
        for row in rows(f'{prefix}_{phase}_glitches.csv'):
            order[(int(row['caso']),row['clase'],row['senal'])][phase].append(row)
    result = []
    for (case, label, signal), phases in sorted(order.items()):
        a,b = phases['pre'],phases['post']
        for i in range(max(len(a),len(b))):
            aa,bb = (a[i] if i<len(a) else {}),(b[i] if i<len(b) else {})
            row = dict(caso=case,clase=label,senal=signal,pulso=i+1)
            for k in ('nivel_espurio','inicio_ps','fin_ps','ancho_ps','amplitud_V','extremo_V'):
                av,bv = aa.get(k,''),bb.get(k,'')
                row[f'{k}_pre'],row[f'{k}_post'] = av,bv
                if k!='nivel_espurio':
                    row[f'{k}_delta'] = float(bv)-float(av) if av and bv else ''
            result.append(row)
    save_csv(f'{prefix}_comparacion_pulsos.csv',result)
    return result


def plot(path, title, subtitle, signals, data, t0, x_min, x_max, spacing):
    width, panel, top, left, right = 1140, 86, 104, 104, 1100
    height = top + panel*len(signals) + 48
    items = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">',
             '<rect width="100%" height="100%" fill="#fff"/>',
             '<g font-family="DejaVu Sans, sans-serif" fill="#172b3c">']
    def txt(x,y,label,size,attrs=''):
        items.append(f'<text x="{x}" y="{y}" font-size="{size}" {attrs}>{escape(str(label))}</text>')
    def line(x,y,tx,ty,color,dash=''):
        attrs = f' stroke-dasharray="{dash}"' if dash else ''
        items.append(f'<line x1="{x:.2f}" x2="{tx:.2f}" y1="{y:.2f}" y2="{ty:.2f}" stroke="{color}"{attrs}/>')
    def xp(t):
        return left+(right-left)*(t-x_min)/(x_max-x_min)
    txt(25,35,title,23)
    txt(25,62,subtitle,15)
    txt(25,85,'Cada panel en voltios. Línea punteada a 0.9 V.',12)
    for i,phase in enumerate(COLORS):
        x = 810+130*i
        line(x,83,x+30,83,COLORS[phase])
        txt(x+37,88,'Pre-layout' if phase=='pre' else 'Post RC',13)
    for i,signal in enumerate(signals):
        y = top+i*panel
        def yp(v):
            return y+8+(panel-18)*(1.95-v)/2.1
        items.append(f'<rect x="{left}" y="{y}" width="{right-left}" height="{panel-4}" fill="#f6f9fc"/>')
        for t in range(0,x_max+1,spacing):
            line(xp(t),y,xp(t),y+panel-4,'#dce5ec')
            if i==len(signals)-1:
                txt(xp(t), y+panel+13,f'{t/1000:g}',11,'text-anchor="middle"')
        for v in (0,0.9,1.8):
            line(left,yp(v),right,yp(v),'#9aabba' if v==0.9 else '#e0e7ed','5 4' if v==0.9 else '')
            txt(left-8,yp(v)+4,f'{v:g}',11,'text-anchor="end"')
        txt(23,y+44,signal,15,'font-weight="bold"')
        for phase,(times,values) in data.items():
            lo = bisect_left(times,t0+x_min)
            hi = bisect_right(times,t0+x_max)
            v = values[signal]
            points = ' '.join(f'{xp(times[k]-t0):.2f},{yp(v[k]):.2f}' for k in range(lo,hi))
            dash = ' stroke-dasharray="7 3"' if phase=='pre' else ''
            items.append(f'<polyline points="{points}" fill="none" stroke="{COLORS[phase]}" stroke-width="1.55"{dash}/>')
    txt((left+right)//2,height-9,'Tiempo desde el primer flanco (ns)',13,'text-anchor="middle"')
    items.append('</g></svg>')
    Path(path).write_text('\n'.join(items)+'\n')


def data(prefix, inputs, signals):
    if prefix == 'RCA4':
        return {p:batch_waveform(f'{prefix}_{p}',inputs,signals) for p in COLORS}
    return {p:waveform(f'{prefix}_{p}_tran.tsv',inputs,signals) for p in COLORS}


def describe(item):
    a,b,c = item['origen']
    a1,b1,c1 = item['destino']
    return f"Caso {item['caso']}. (A, B, Cin) = ({a:04b}, {b:04b}, {c}) → ({a1:04b}, {b1:04b}, {c1})"


def main():
    paired_pulses('FA')
    pulses = paired_pulses('RCA4')
    schedule = {}
    for batch in range(BATCH_COUNT):
        for item in json.loads(Path(f'estimulos_RCA4_{batch:02d}.json').read_text()):
            item['inicio_ps'] += batch*BATCH_PS
            schedule[item['caso']] = item
    fa_origin = json.loads(Path('estimulos_FA.json').read_text())[0]['inicio_ps']
    plot('referencia_FA_111_a_101.svg','Full Adder aislado · 111 → 101',
         'Cae B. A y Cin permanecen altos. Carga de 10 fF en S y Cout.',
         ('B','C1','C2','Cout','S'), data('FA',('A','B','Cin'), FA_SIGNALS),fa_origin,-320,5000,1000)
    directed_cls = 'hazard_FA0_111_a_101'
    hazard = [r for r in pulses if r['clase']==directed_cls and r['ancho_ps_post']]
    best = None
    for signal in ('Cout','C3','C2','C1'):
        best = max((r for r in hazard if r['senal']==signal),
                   key=lambda row: float(row['ancho_ps_post']), default=None)
        if best:
            break
    assert best is not None
    table = rows('comparacion_medidas.csv')
    directed_classes = {directed_cls,'hazard_FA0_111_a_011','hazard_FA0_inverso'}
    directed = [row for row in table if row['clase'] in directed_classes]
    save_csv('hazards_dirigidos_medidas.csv',directed)
    save_csv('hazards_dirigidos_pulsos.csv',[r for r in pulses if r['clase'] in directed_classes])
    delay = max((r for r in table if r['clase']=='propaga_Cin_subida' and r['senal']=='Cout'),
                key=lambda row:float(row['retardo_ps_post']))
    wave = data('RCA4',INPUTS,RCA_SIGNALS)
    signals = ('C1','C2','C3','Cout','S0','S1','S2','S3')
    for selected, path, title, source in (
          (best,'RCA4_hazard_FA0.svg','RCA4 · Pulso generado por FA0 al caer B0','B0'),
          (delay,'RCA4_propagacion_Cin.svg','RCA4 · Propagación por las cuatro etapas','Cin')):
        item = schedule[int(selected['caso'])]
        plot(path,title,describe(item),(source,*signals),wave,item['inicio_ps'],-400,12000,2000)
    for row in (best,delay):
        print(row)


if __name__ == '__main__':
    main()
