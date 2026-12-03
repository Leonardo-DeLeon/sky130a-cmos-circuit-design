"""Export standalone SVG waveforms and pre/post pulse comparisons."""
from bisect import bisect_left, bisect_right
from collections import defaultdict
import csv
from html import escape
from pathlib import Path
import json

from banco import BATCH_COUNT, BATCH_PS, BATCH_SIZE, INPUTS, OUTPUTS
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
    if prefix == 'CMP4':
        return {p:batch_waveform(f'{prefix}_{p}',inputs,signals) for p in COLORS}
    return {p:waveform(f'{prefix}_{p}_tran.tsv',inputs,signals) for p in COLORS}


def describe(item):
    a,b = item['origen']>>4,item['origen']&15
    a1,b1 = item['destino']>>4,item['destino']&15
    return f"Caso {item['caso']}. (A, B) = ({a:04b}, {b:04b}) → ({a1:04b}, {b1:04b}). {item['clase']}."


def compare_onehot():
    pre=rows('CMP4_pre_onehot.csv')
    post=rows('CMP4_post_onehot.csv')
    summary=[]
    for case in range(BATCH_SIZE*BATCH_COUNT):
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


def characterize_hazards(schedule):
    details,summaries=[],[]
    selected={i:r for i,r in schedule.items() if r['clase'].startswith('hazard')}
    for phase in ('pre','post'):
        prefix=f'CMP4_{phase}'
        measures=defaultdict(dict)
        for row in rows(prefix+'_medidas.csv'):
            measures[int(row['caso'])][row['senal']]=row
        crossings_table=defaultdict(list)
        for row in rows(prefix+'_cruces.csv'):
            crossings_table[(int(row['caso']),row['senal'])].append(
                (float(row['ps']),int(row['sentido'])))
        pulse_table=defaultdict(list)
        for row in rows(prefix+'_glitches.csv'):
            pulse_table[(int(row['caso']),row['senal'])].append(row)
        intervals=defaultdict(list)
        for row in rows(prefix+'_onehot.csv'):
            intervals[int(row['caso'])].append(row)
        for i,stim in selected.items():
            base=dict(caso=i,clase=stim['clase'],fase=phase,A_inicial=stim['origen']>>4,
                      A_final=stim['destino']>>4,B_inicial=stim['origen']&15,B_final=stim['destino']&15)
            stats={}
            for signal in CMP_SIGNALS:
                r=measures[i][signal]
                key=i,signal
                pulses=pulse_table[key]
                width=max((float(q['ancho_ps']) for q in pulses),default=0.0)
                amplitude=max((float(q['amplitud_V']) for q in pulses),default=0.0)
                min_v,max_v=map(float,(r['min_V'],r['max_V']))
                excursion=(1.8-min_v if r['origen']=='1' else max_v)
                stats[signal]=(width,min_v,max_v,excursion)
                details.append(dict(**base,senal=signal,origen=r['origen'],destino=r['destino'],
                                    min_V=min_v,max_V=max_v,max_excursion_V=excursion,
                                    cruces_ps=json.dumps(crossings_table[key]),
                                    pulso_max_ps=width,pulso_amplitud_max_V=amplitude,
                                    asentamiento_ps=r['asentamiento_ps']))
            _,half,relation,*_ = stim['clase'].split('_')
            driver=f'{relation}_{half}'
            active,=(k for k in OUTPUTS if measures[i][k]['origen']=='1')
            assert all(measures[i][p]['origen']==measures[i][p]['destino'] for p in OUTPUTS),base
            def largest(flag):
                return max((float(r['ancho_ps']) for r in intervals[i] if flag(r['altas'])),default=0.0)
            dp,dmin,_,da=stats[driver]
            op,omin,_,oa=stats[active]
            summaries.append(dict(**base,senal_bloque=driver,senales_salida_H_ideal=active,
                                  pulso_bloque_ps=dp,min_bloque_V=dmin,excursion_bloque_V=da,
                                  pulso_salida_activa_ps=op,min_salida_activa_V=omin,excursion_salida_V=oa,
                                  ancho_salida_div_bloque=op/dp if dp else '',
                                  max_cero_salidas_ps=largest(lambda n:n=='0'),
                                  max_salidas_multiples_ps=largest(lambda n:n in ('2','3')),
                                  **{f'pulso_{p}_ps':stats[p][0] for p in OUTPUTS}))
    save_csv('hazards_senales.csv',details)
    save_csv('hazards_transferencia.csv',summaries)
    for row in summaries:
        print(row)


def main():
    paired_pulses('CMP4')
    compare_onehot()
    schedule={}
    for batch in range(BATCH_COUNT):
        for item in json.loads(Path(f'estimulos_CMP4_{batch:02d}.json').read_text()):
            item['inicio_ps']+=batch*BATCH_PS
            schedule[item['caso']]=item
    characterize_hazards(schedule)
    table=rows('comparacion_medidas.csv')
    delay=max((r for r in table if r['senal'] in OUTPUTS and r['retardo_ps_post']),
              key=lambda row:float(row['retardo_ps_post']))
    wave=data('CMP4',INPUTS,CMP_SIGNALS)
    for i,path,title,signals in (
          (0,'CMP4_hazard_H.svg','CMP4 · Glitch en el comparador superior',('LT_H','EQ_H','LT_L')),
          (3,'CMP4_hazard_L.svg','CMP4 · Glitch en el inferior con pares altos iguales',('LT_L','EQ_H','LT_H')),
          (5,'CMP4_hazard_enmascarado.svg','CMP4 · Glitch inferior con prioridad del bloque superior',('LT_L','EQ_H','GT_H')),
          (int(delay['caso']),'CMP4_retardo.svg','CMP4 · Mayor retardo con una entrada que cambia',('GT_H','EQ_H','LT_H'))):
        item=schedule[i]
        ins=tuple(p for p in INPUTS if p in item['desfases_ps'])
        plot(path,title,describe(item),(*ins,*signals,*OUTPUTS),wave,item['inicio_ps'],-400,20000,2500)
    print('Mayor retardo',delay)


if __name__=='__main__':
    main()
