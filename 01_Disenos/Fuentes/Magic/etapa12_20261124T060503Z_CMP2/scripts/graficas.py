"""Export standalone SVG waveforms and pre/post pulse comparisons."""
from bisect import bisect_left, bisect_right
from collections import defaultdict
import csv
from html import escape
from pathlib import Path
import json

from banco import BATCH_COUNT, BATCH_PS, INPUTS
from evaluar import CMP_SIGNALS, batch_waveform, save_csv, waveform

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
    if prefix == 'CMP2':
        return {p:batch_waveform(f'{prefix}_{p}',inputs,signals) for p in COLORS}
    return {p:waveform(f'{prefix}_{p}_tran.tsv',inputs,signals) for p in COLORS}


def describe(item):
    a,b = item['origen']>>2,item['origen']&3
    a1,b1 = item['destino']>>2,item['destino']&3
    return f"Caso {item['caso']}. (A, B) = ({a:02b}, {b:02b}) → ({a1:02b}, {b1:02b}). {item['clase']}."


def compare_onehot():
    pre=rows('CMP2_pre_onehot.csv')
    post=rows('CMP2_post_onehot.csv')
    summary=[]
    for case in range(112):
        for n in (0,2,3):
            widths=[]
            counts=[]
            for source in (pre,post):
                group=[float(r['ancho_ps']) for r in source if r['caso']==str(case) and r['altas']==str(n)]
                widths.append(max(group,default=0.0))
                counts.append(len(group))
            summary.append(dict(caso=case,altas=n,cuenta_pre=counts[0],cuenta_post=counts[1],
                                mayor_ps_pre=widths[0],mayor_ps_post=widths[1],
                                mayor_ps_delta=widths[1]-widths[0]))
    save_csv('comparacion_onehot.csv',summary)
    return post


def main():
    paired_pulses('CMP2')
    intervals=compare_onehot()
    schedule={}
    for batch in range(BATCH_COUNT):
        for item in json.loads(Path(f'estimulos_CMP2_{batch:02d}.json').read_text()):
            item['inicio_ps']+=batch*BATCH_PS
            schedule[item['caso']]=item
    best=max((r for r in intervals if r['relacion_asentada_igual']=='True'),
             key=lambda r:float(r['ancho_ps']))
    table=rows('comparacion_medidas.csv')
    delay=max((r for r in table if r['senal'] in ('GT','EQ','LT') and r['retardo_ps_post']),
              key=lambda row:float(row['retardo_ps_post']))
    wave=data('CMP2',INPUTS,CMP_SIGNALS)
    for selected,path,title in (
          (best,'CMP2_glitch.svg','CMP2 · Glitch con relación inicial y final iguales'),
          (delay,'CMP2_retardo.svg','CMP2 · Mayor retardo con una entrada que cambia')):
        item=schedule[int(selected['caso'])]
        inputs=tuple(p for p in INPUTS if p in item['desfases_ps'])
        signals=(*inputs,'E1','E0','GT','EQ','LT')
        plot(path,title,describe(item),signals,wave,item['inicio_ps'],-400,12000,2000)
    print('Glitch con relación constante',best)
    print('Mayor retardo',delay)


if __name__=='__main__':
    main()
