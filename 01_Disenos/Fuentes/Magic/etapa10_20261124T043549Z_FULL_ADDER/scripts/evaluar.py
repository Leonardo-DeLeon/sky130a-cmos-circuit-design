"""Verify the Full Adder outputs and internal nets and characterize switching excursions."""
import argparse
from bisect import bisect_left,bisect_right
from collections import Counter
import csv
from dataclasses import dataclass
import json
from math import isfinite
from pathlib import Path

from banco import INPUTS, INTERNALS, OUTPUTS, VDD, bits, expected

SIGNALS = (*INPUTS,*OUTPUTS,*INTERNALS)
LOW,MID,HIGH = 0.2*VDD,0.5*VDD,0.8*VDD


def csv_read(path):
    with Path(path).open() as file:
        return list(csv.DictReader(file))


def csv_write(path,rows,fields=None):
    with Path(path).open('w',newline='') as file:
        writer=csv.DictWriter(file,fieldnames=fields or list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def read_tsv(path,header=False):
    with Path(path).open() as file:
        if header:
            next(file)
        values=[tuple(float(x) for x in ln.split()) for ln in file if ln.strip()]
    columns=10 if header else 7
    assert values and all(len(row)==columns and all(map(isfinite,row)) for row in values), path
    return values


@dataclass
class Trace:
    time: tuple
    volts: tuple

    def value(self,t):
        i=bisect_left(self.time,t)
        if i<len(self.time) and self.time[i]==t:
            return self.volts[i]
        assert 0<i<len(self.time),t
        x0,x1=self.time[i-1:i+1]
        v0,v1=self.volts[i-1:i+1]
        return v0+(v1-v0)*(t-x0)/(x1-x0)

    def samples(self,first,last):
        i,j=bisect_right(self.time,first),bisect_left(self.time,last)
        return [(first,self.value(first)),*zip(self.time[i:j],self.volts[i:j]),(last,self.value(last))]

    def bounds(self,first,last):
        v=[volt for _,volt in self.samples(first,last)]
        return min(v),max(v)

    def crossings(self,first,last,threshold):
        points=self.samples(first,last)
        events=[]
        for (x0,v0),(x1,v1) in zip(points,points[1:]):
            if (v0>=threshold)!=(v1>=threshold):
                x=x0+(x1-x0)*(threshold-v0)/(v1-v0)
                events.append((x,int(v1>=threshold)))
        return events


def accepts(lo,hi,bit):
    return HIGH<=lo and hi<=VDD+0.05 if bit else -0.05<=lo and hi<=LOW


def dc(phase):
    raw=read_tsv(f'FA_{phase}_dc.tsv')
    assert [r[0] for r in raw]==list(range(8))
    result=[]
    for idx,a,b,cin,s,cout,current in raw:
        code=int(idx)
        assert all(abs(v-bit*VDD)<1e-7 for v,bit in zip((a,b,cin),bits(code)))
        goal=expected(code)
        valid=[accepts(v,v,x) for v,x in zip((s,cout),goal)]
        result.append(dict(ABCin=f'{code:03b}',S_esperada=goal[0],Cout_esperada=goal[1],
                           S_V=s,Cout_V=cout,I_VDD_A=-current,salidas_correctas=sum(valid),cumple=all(valid)))
    csv_write(f'{phase}_dc.csv',result)
    return result


def states(code):
    a,b,cin=bits(code)
    s1=a^b
    return dict(zip((*OUTPUTS,*INTERNALS),(*expected(code),s1,a&b,s1&cin)))


def scan_dynamic(plan,traces):
    tests,delays,glitches=[],[],[]
    for p in plan:
        case=int(p['caso'])
        t0,origin,end=(int(p[k]) for k in ('inicio_ps','muestra_origen_ps','muestra_destino_ps'))
        old,new=(int(p[k],2) for k in ('origen','destino'))
        for t,code in [(origin,old),(end,new)]:
            assert all(abs(tr.value(t)-b*VDD)<1e-7 for tr,b in zip(traces,bits(code))), (case,t)
        current={**p,'cumple':True}
        for i,pin in enumerate((*OUTPUTS,*INTERNALS)):
            tr=traces[len(INPUTS)+i]
            start,target=states(old)[pin],states(new)[pin]
            current[f'{pin}_origen_V']=tr.value(origin)
            current[f'{pin}_destino_V']=tr.value(end)
            correct=accepts(*tr.bounds(origin-1000,origin),start) and accepts(*tr.bounds(end-1000,end),target)
            current[f'{pin}_cumple']=correct
            current['cumple']&=correct
            events=tr.crossings(t0,end,MID)
            assert int(tr.value(t0)>=MID)==start and int(tr.value(end)>=MID)==target, (p,pin)
            low,high=tr.bounds(t0,end)
            current[f'{pin}_min_V']=low
            current[f'{pin}_max_V']=high
            stable_limit=HIGH if target else LOW
            settled=tr.crossings(t0,end,stable_limit)
            assert int(tr.value(end)>=stable_limit)==target, (p,pin)
            current[f'{pin}_asentamiento_ps']=settled[-1][0]-t0 if settled else 0
            if start!=target:
                assert events and events[-1][1]==target, (case,pin,events)
                if pin in OUTPUTS and int(p['hamming'])==1:
                    j=next(j for j,(a,b) in enumerate(zip(bits(old),bits(new))) if a!=b)
                    source=traces[j].crossings(t0,end,MID)
                    assert len(source)==1
                    event_in,event_out=source[0][0],events[-1][0]
                    assert event_out>=event_in
                    from_v,to_v=(LOW,HIGH) if target else (HIGH,LOW)
                    x1=[t for t,k in tr.crossings(t0,end,from_v) if k==target and t<=event_out][-1]
                    x2=next(t for t,k in tr.crossings(t0,end,to_v) if k==target and t>=event_out)
                    delays.append(dict(caso=case,salida=pin,entrada=INPUTS[j],flanco='subida' if target else 'bajada',
                                       tpd_ps=event_out-event_in,transicion_20_80_ps=x2-x1))
            for (begin,level),(finish,_) in zip(events[::2],events[1::2]):
                v0,v1=tr.bounds(begin,finish)
                glitches.append(dict(caso=case,origen=p['origen'],destino=p['destino'],modo=p['modo'],salida=pin,
                                     tipo='nivel_constante' if start==target else 'rebote',
                                     nivel_espurio=level,inicio_ps=begin-t0,fin_ps=finish-t0,
                                     ancho_ps=finish-begin,extremo_V=v1 if level else v0))
        tests.append(current)
    return tests,delays,glitches


def evaluate(phase,plan):
    traces_raw=read_tsv(f'FA_{phase}_tran.tsv',True)
    t=tuple(r[0]*1e12 for r in traces_raw)
    assert all(a<b for a,b in zip(t,t[1:]))
    traces=[Trace(t,tuple(v)) for v in zip(*(r[1:6]+r[7:] for r in traces_raw))]
    cases,dly,gl=scan_dynamic(plan,traces)
    dc_rows=dc(phase)
    assert Counter(row['salida'] for row in dly)=={'S':24,'Cout':12}
    assert Counter((row['salida'],row['entrada']) for row in dly)=={
        (y,p):(8 if y=='S' else 4) for y in OUTPUTS for p in INPUTS}
    gl_public=[x for x in gl if x['salida'] in OUTPUTS]
    gl_internal=[x for x in gl if x['salida'] in INTERNALS]
    csv_write(f'{phase}_tran.csv',cases)
    csv_write(f'{phase}_retardos.csv',dly)
    pulse_fields=['caso','origen','destino','modo','salida','tipo',
                  'nivel_espurio','inicio_ps','fin_ps','ancho_ps','extremo_V']
    csv_write(f'{phase}_glitches.csv',gl_public,pulse_fields)
    csv_write(f'{phase}_glitches_internos.csv',gl_internal,pulse_fields)
    props={}
    for pin in OUTPUTS:
        props[pin]=dict(VOL_max_V=max(row[f'{pin}_V'] for row in dc_rows if row[f'{pin}_esperada']==0),
                        VOH_min_V=min(row[f'{pin}_V'] for row in dc_rows if row[f'{pin}_esperada']==1),
                        tPLH_max_ps=max(row['tpd_ps'] for row in dly if row['salida']==pin and row['flanco']=='subida'),
                        tPHL_max_ps=max(row['tpd_ps'] for row in dly if row['salida']==pin and row['flanco']=='bajada'),
                        asentamiento_max_ps=max(row[f'{pin}_asentamiento_ps'] for row in cases))
    summary=dict(dc_correctos=sum(x['cumple'] for x in dc_rows),niveles_correctos=sum(x['salidas_correctas'] for x in dc_rows),
                 tran_correctos=sum(x['cumple'] for x in cases),retardos=len(dly),filas_onda=len(t),
                 glitch_por_salida=dict(Counter(x['salida'] for x in gl_public)),
                 glitch_internos=dict(Counter(x['salida'] for x in gl_internal)),
                 pulso_mas_ancho=max(gl_public,key=lambda r:r['ancho_ps'],default=None),salidas=props,
                 cin_cout=[dict(r,AB=cases[r['caso']]['origen'][:2]) for r in dly
                           if r['salida']=='Cout' and r['entrada']=='Cin'])
    return summary,traces,cases,dly,gl_public


def draw(file,stim,results,description):
    t0=int(stim['inicio_ps'])
    num=int(stim['caso'])
    max_t=max(e[2][num][p+'_asentamiento_ps'] for e in results.values() for p in OUTPUTS)
    start,stop=t0-200,t0+max(1000,200*((int(max_t)+399)//200))
    x0,span,rh=94,1050,65
    height=132+rh*len(SIGNALS)
    xmap=lambda t:x0+span*(t-start)/(stop-start)
    body=[f'<svg xmlns="http://www.w3.org/2000/svg" width="1180" height="{height}" viewBox="0 0 1180 {height}">',
          '<rect width="100%" height="100%" fill="white"/>',
          '<g font-family="sans-serif" font-size="14" fill="#243249">',
          f'<text x="{x0}" y="28" font-size="20">Full Adder · {description} · {stim["origen"]} → {stim["destino"]} · {stim["modo"]}</text>',
          f'<text x="{x0}" y="53" fill="#174c9a">pre-layout</text>']
    if 'post' in results:
        body.append(f'<text x="{x0+117}" y="53" fill="#b83c27">post-layout</text>')
    for i,pin in enumerate(SIGNALS):
        y=72+i*rh
        h=44
        body.extend([f'<text x="17" y="{y+30}" font-weight="bold">{pin}</text>',
                     f'<text x="50" y="{y+5}">1.8</text>',f'<text x="63" y="{y+h+5}">0</text>',
                     f'<path d="M{x0} {y} h{span} M{x0} {y+h} h{span}" stroke="#d1dce6"/>',
                     f'<path d="M{x0} {y+h/2} h{span}" stroke="#b2bdc8" stroke-dasharray="4 4"/>'])
        for t in range(start,stop+1,200):
            x=xmap(t)
            body.append(f'<path d="M{x:.2f} {y} v{h}" stroke="#d1dce6"/>')
            if i==len(SIGNALS)-1:
                body.append(f'<text x="{x:.2f}" y="{y+h+20}" text-anchor="middle">{t-t0}</text>')
        for phase,(_,traces,*_) in results.items():
            if i<len(INPUTS) and phase=='post':
                continue
            poly=' '.join(f'{xmap(t):.2f},{y+h*(1-v/VDD):.2f}' for t,v in traces[i].samples(start,stop))
            line='stroke="#174c9a"' if phase=='pre' else 'stroke="#b83c27" stroke-dasharray="5 2"'
            body.append(f'<polyline points="{poly}" fill="none" stroke-width="1.8" {line}/>')
    body.append(f'<text x="1140" y="{height-15}" text-anchor="end">Tiempo relativo (ps)</text></g></svg>')
    Path(file).write_text('\n'.join(body)+'\n')


def main(post):
    plan=csv_read('estimulos.csv')
    assert Counter((p['modo'],p['hamming']) for p in plan)=={
        ('alineado','1'):24,('alineado','2'):24,('alineado','3'):8,('desfasado','2'):24,('desfasado','3'):8}
    stages={p:evaluate(p,plan) for p in ('pre','post') if p=='pre' or post}
    report={p:v[0] for p,v in stages.items()}
    independent=read_tsv('TB_FULL_ADDER_tran.tsv',True)
    ref=read_tsv('FA_pre_tran.tsv',True)
    assert len(independent)==len(ref)
    diff=[max(abs(a[k]-b[k]) for a,b in zip(ref,independent)) for k in (0,1,2,3,4,5,7,8,9)]
    assert diff[0]<1e-18 and max(diff[1:])<=1e-5, diff
    t=tuple(row[0]*1e12 for row in independent)
    bench_traces=[Trace(t,tuple(v)) for v in zip(*(r[1:6]+r[7:] for r in independent))]
    bench_cases,bench_delays,_=scan_dynamic(plan,bench_traces)
    assert len(bench_cases)==88 and all(r['cumple'] for r in bench_cases)
    assert len(bench_delays)==36
    report['banco_xschem']=dict(filas=len(ref),delta_t_s=diff[0],delta_max_nodos_V=max(diff[1:]),
                               tolerancia_cotejo_V=1e-5,transiciones_correctas=len(bench_cases))
    if post:
        comparison=[]
        for a,b in zip(stages['pre'][3],stages['post'][3]):
            keys=('caso','salida','entrada','flanco')
            assert all(a[k]==b[k] for k in keys)
            delta=dict((k,a[k]) for k in keys)
            for k in ('tpd_ps','transicion_20_80_ps'):
                delta.update({k+'_pre':a[k],k+'_post':b[k],k+'_delta':b[k]-a[k]})
            comparison.append(delta)
        csv_write('comparacion_retardos.csv',comparison)
        static=[]
        for a,b in zip(csv_read('pre_dc.csv'),csv_read('post_dc.csv')):
            assert a['ABCin']==b['ABCin']
            static.extend(dict(ABCin=a['ABCin'],salida=p,pre_V=a[p+'_V'],post_V=b[p+'_V'],
                               delta_V=float(b[p+'_V'])-float(a[p+'_V'])) for p in OUTPUTS)
        csv_write('comparacion_dc.csv',static)
        worst_cin=max(report['post']['cin_cout'],key=lambda r:r['tpd_ps'])
        draw('cin_cout.svg',plan[worst_cin['caso']],stages,'camino Cin a Cout')
        aligned=next(p for p in plan if p['origen']=='011' and p['destino']=='110' and p['modo']=='alineado')
        draw('conmutacion_acarreo.svg',aligned,stages,'relevo de caminos de acarreo')
        carry_glitches=[r for r in stages['post'][4] if r['salida']=='Cout']
        if carry_glitches:
            max_carry=max(carry_glitches,key=lambda r:r['ancho_ps'])
            draw('peor_glitch_cout.svg',plan[max_carry['caso']],stages,'pulso de Cout')
        pulse=max((r for e in stages.values() for r in e[4]),key=lambda r:r['ancho_ps'],default=None)
        if pulse:
            draw('glitch_max.svg',plan[pulse['caso']],stages,'máxima excursión a 0.9 V')
    else:
        pulse=max(stages['pre'][4],key=lambda r:r['ancho_ps'],default=None)
        draw('transitorio_pre.svg',plan[pulse['caso']] if pulse else plan[0],stages,'respuesta nominal')
    fp=Path('resultados_pre_post.json' if post else 'resultados_pre.json')
    fp.write_text(json.dumps(report,indent=2,ensure_ascii=False)+'\n')
    print(json.dumps(report,indent=2,ensure_ascii=False))
    assert all(v[0]['dc_correctos']==8 and v[0]['niveles_correctos']==16 and v[0]['tran_correctos']==88 for v in stages.values())


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--post',action='store_true')
    main(parser.parse_args().post)
