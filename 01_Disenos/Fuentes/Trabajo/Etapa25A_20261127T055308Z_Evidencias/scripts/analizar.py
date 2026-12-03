"""Analysis of the saved, adaptive Ngspice time grids."""
import csv
import json
from pathlib import Path
import re

import numpy as np
from adquirir import UNIT, sha, table

PAIRS = {'VGS':('G','S'),'VGD':('G','D'),'VDS':('D','S'),'VBS':('B','S'),'VBD':('B','D')}
LIMITS = {
    'nfet': {'VGS':(0.,1.95),'VDS':(0.,1.95),'VBS':(-1.95,.3)},
    'pfet': {'VGS':(-1.95,0.),'VDS':(-1.95,0.),'VBS':(-.1,1.95)},
}


def crosses(time, v, threshold):
    up = v >= threshold
    ix = np.flatnonzero(up[:-1] != up[1:])
    pt = time[ix] + (threshold-v[ix])*(time[ix+1]-time[ix])/(v[ix+1]-v[ix])
    return pt,up[ix+1]


def window(t, v, start, end):
    part = slice(np.searchsorted(t,start,side='right'),np.searchsorted(t,end,side='left'))
    return np.r_[start,t[part],end],np.r_[np.interp(start,t,v),v[part],np.interp(end,t,v)]


def intervals(t,v,bound,above):
    mask = v>bound if above else v<bound
    edge = np.flatnonzero(mask[:-1] != mask[1:])
    times = t[edge] + (bound-v[edge])*(t[edge+1]-t[edge])/(v[edge+1]-v[edge])
    starts = np.r_[t[0],times[mask[edge+1]]] if mask[0] else times[mask[edge+1]]
    ends = np.r_[times[~mask[edge+1]],t[-1]] if mask[-1] else times[~mask[edge+1]]
    assert len(starts)==len(ends)
    return starts,ends


def gate(name):
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt

    folder=UNIT/name
    history=folder/'historico/historico_work'
    pre=np.loadtxt(folder/f'{name}_pre_waveforms.txt',skiprows=1).T
    post=np.loadtxt(history/f'{name}_waveforms.txt',skiprows=1).T
    truth=lambda a,b: int(not (a or b)) if name=='NOR2' else int(a and b)
    windows=[]
    transitions=[]
    traces=[]
    for mode, wave, log in (('pre',pre,folder/'ngspice.log'),('post',post,history/'POST_tt_27.log')):
        t,a,b,z=wave
        t=t*1e9
        assert np.all(np.diff(t)>0) and np.isfinite(wave).all() and t[0]==0 and t[-1]==340
        hits={int(i):float(v) for i,v in re.findall(r'^z(\d\d)\s*=\s*([-+\deE.]+)',log.read_text(errors='replace'),re.M)}
        assert len(hits)==17
        bits=[]
        for i in range(17):
            tm=15+20*i
            av,bv,out=[np.interp(tm,t,w) for w in (a,b,z)]
            ab=int(av>.9),int(bv>.9)
            bit=truth(*ab)
            ts, zs = window(t,z,tm-5,tm+4)
            lo,hi=float(min(zs)),float(max(zs))
            passed=lo>=1.26 and hi<=1.818 if bit else lo>=-.018 and hi<=.54
            assert passed and abs(hits[i]-out)<2e-6,(name,mode,i,hits[i],out)
            bits.append(ab)
            windows.append([mode,i,tm,*ab,bit,out,lo,hi,'PASS'])
        assert set(bits)=={(0,0),(0,1),(1,0),(1,1)}
        for i,(prev,nxt) in enumerate(zip(bits,bits[1:]),1):
            start,end=20*i,20*i+19
            localt,localz=window(t,z,start,end)
            z50,up=crosses(localt,localz,.9)
            old,new=truth(*prev),truth(*nxt)
            changed=''.join(pin for pin,p,n in zip('AB',prev,nxt) if p!=n)
            # PWL begins exactly at start. All active inputs cross 50% together.
            t50=start+.05 if changed else None
            if changed:
                for pin,signal in zip('AB',(a,b)):
                    if pin in changed:
                        assert abs(np.interp(t50,t,signal)-.9)<1e-7
            delay=slew=None
            if old!=new:
                expected=z50[up==(new==1)]
                assert len(expected)>0 and t50 is not None
                delay=(expected[0]-t50)*1000
                crossings=[]
                for threshold in ((.36,1.44) if new else (1.44,.36)):
                    times,dirs=crosses(localt,localz,threshold)
                    candidates=times[(dirs==(new==1)) & ((times<=expected[0]) if not crossings else (times>=expected[0]))]
                    assert len(candidates)
                    crossings.append(candidates[-1] if len(crossings)==0 else candidates[0])
                slew=(crossings[1]-crossings[0])*1000
            wrong_ns=None
            if old==new:
                starts,ends=intervals(localt,localz,.9,above=(old==0))
                wrong_ns=float(np.sum(ends-starts))
            transitions.append([mode,start,''.join(map(str,prev)),''.join(map(str,nxt)),changed,
                                old,new,len(z50),max(0,len(z50)-int(old!=new)),
                                wrong_ns,delay,slew,float(min(localz)),float(max(localz))])
        traces.append((mode,t,a,b,z,bits))
    assert traces[0][5]==traces[1][5]
    table(folder/'estados_asentados.csv',
          ['fase','ventana','t_ns','A','B','esperado','Z_V','Z_min_ventana_V','Z_max_ventana_V','resultado'],windows)
    details=['fase','evento_ns','AB_origen','AB_destino','entradas_activas','Z_anterior','Z_final',
             'cruces_50','cruces_50_adicionales','tiempo_logica_erronea_ns','retardo_50_ps',
             'flanco_20_80_ps','Z_min_V','Z_max_V']
    table(folder/'transiciones.csv',details,transitions)
    comparison=[]
    for p,q in zip(transitions[:16],transitions[16:]):
        assert p[1:7]==q[1:7]
        delta=[q[j]-p[j] if p[j] is not None and q[j] is not None else None for j in (7,9,10,11,12,13)]
        comparison.append(p[1:7]+[item for j in (7,9,10,11,12,13) for item in (p[j],q[j])]+delta)
    labels=[details[j] for j in (7,9,10,11,12,13)]
    table(folder/'comparacion_transiciones.csv',details[1:7]+[f'{mode}_{label}' for label in labels for mode in ('pre','post')]+[f'delta_post_menos_pre_{label}' for label in labels],comparison)
    for zoom in (False,True):
        if zoom:
            changes=[row[1] for row in transitions[:16] if row[4]]
            number=len(changes)
            fig, axes=plt.subplots((number+2)//3,3,figsize=(12,2.1*((number+2)//3)),squeeze=False)
            for axis in axes.flat:
                axis.set_visible(False)
            for axis,start in zip(axes.flat,changes):
                axis.set_visible(True)
                for mode,t,a,b,z,_ in traces:
                    select=(t>=start-.12)&(t<=start+1.6)
                    axis.plot(t[select]-start,z[select],label=mode,linewidth=1.3)
                axis.axhline(.9,color='#777777',linewidth=.5)
                axis.set(title=f'Evento a {start} ns',xlabel='Tiempo relativo (ns)',ylabel='Z (V)')
            axes.flat[0].legend()
        else:
            fig,axes=plt.subplots(2,1,figsize=(11,5),height_ratios=(1,2),sharex=True)
            _,t,a,b,_,_=traces[0]
            axes[0].plot(t,a,label='A',linewidth=1.2)
            axes[0].plot(t,b,label='B',linewidth=1,linestyle='--')
            axes[0].set_ylabel('Entradas (V)')
            for mode,t,_,_,z,_ in traces:
                axes[1].plot(t,z,label=mode,linewidth=1.4,linestyle='--' if mode=='post' else '-')
            axes[1].scatter([w[2] for w in windows[:17]],[w[6] for w in windows[:17]],s=12,label='Muestras pre')
            axes[1].set(xlabel='Tiempo (ns)',ylabel='Salida Z (V)')
            for axis in axes:
                axis.legend(loc='center left',bbox_to_anchor=(1, .5))
        fig.suptitle(f'{name} compacta · TT, 1.8 V, 27 °C, 10 fF')
        fig.tight_layout()
        fig.savefig(folder/('transiciones.svg' if zoom else 'formas_pre_post.svg'))
        plt.close(fig)


def raw(path):
    with path.open('rb') as fd:
        header=[]
        for line in fd:
            if line==b'Binary:\n':
                break
            header.append(line.decode().strip())
        columns=int(next(line.split(':')[1] for line in header if line.startswith('No. Variables:')))
        points=int(next(line.split(':')[1] for line in header if line.startswith('No. Points:')))
        names=[line.split()[1] for line in header[header.index('Variables:')+1:]]
        data=np.fromfile(fd,dtype='<f8')
    assert 'Flags: real' in header and len(names)==columns and data.size==points*columns
    data=data.reshape((points,columns))
    assert np.isfinite(data).all()
    t=data[:,0]*1e9
    assert t[0]==0.0 and abs(t[-1]-55)<1e-8 and np.all(np.diff(t)>0)
    return t, dict(zip(names,data.T))


def study_ring():
    folder=UNIT/'RING5'
    maps=list(csv.DictReader((folder/'mapa_terminales.csv').open()))
    limits_rows=[(k,n,*ab,'SkyWater SKY130 PDK Device Details')
                 for k, metrics in LIMITS.items() for n,ab in metrics.items()]
    table(folder/'limites_publicados.csv',['modelo','diferencia','min_V','max_V','fuente'],limits_rows)
    output=[]; freq=[]; rawindex=[]; quality=[]
    fields=['fase','caso','vdd_V','metodo_paso','ventana','mos_esquematico','mos_fisico','modelo','magnitud']
    summary={}
    with (folder/'intervalos_fuera_de_rango.csv').open('w',newline='') as file:
        outside=csv.writer(file)
        outside.writerow(fields+['lado','limite_V','inicio_ns','fin_ns','duracion_ns'])
        for phase in ('pre','post'):
            for case,vdd in (('C_pos',1.8),('VDD_1p85',1.85)):
                setup=json.loads((folder/'historico'/phase/case/'medidas.json').read_text())
                historical=setup['frecuencia_MHz']
                reference_start=setup['estable_desde_ns']
                here=folder/phase/case
                for run in sorted(here.iterdir()):
                    path=run/'ondas.raw'
                    time,vectors=raw(path)
                    targets={row[f'{phase}_{role}'] for row in maps for role in 'DGSB'}
                    required={f'v({node})' for node in targets if node!='0'}
                    assert required <= vectors.keys(),required-vectors.keys()
                    if '0' in targets:
                        vectors['v(0)']=np.zeros_like(time)
                    t_cross,rise=crosses(time,vectors['v(xosc.n5)'],vdd*.5)
                    t_late=t_cross[rise & (t_cross>=.6*time[-1])]
                    periods=np.diff(t_late)
                    assert len(periods)>=13
                    measured=1000/float(np.mean(periods))
                    freq.append([phase,case,vdd,run.name,historical,measured,
                                 100*(measured/historical-1),len(periods),t_late[0],t_late[-1],
                                 float(max(np.diff(time)))*1000])
                    rawindex.append([path.relative_to(UNIT),sha(path),path.stat().st_size,len(time),len(vectors)-('0' in targets),len(required)])
                    if run.name=='trap_0.5ps':
                        names=sorted(required|{'v(vdd)','v(out)','v(xosc.n5)'})
                        np.savetxt(run/'nodos_terminales.csv',np.column_stack([time]+[vectors[n] for n in names]),
                                   delimiter=',',fmt='%.17g',header=','.join(['tiempo_ns']+names),comments='')
                    for row in maps:
                        terminals={role:row[f'{phase}_{role}'] for role in 'DGSB'}
                        values={role:vectors[f'v({node})'] for role,node in terminals.items()}
                        model='nfet' if '__nfet_' in row['modelo'] else 'pfet'
                        inst=row['mos_esquematico'] if phase=='pre' else row['mos_rc']
                        for magnitude,(plus,minus) in PAIRS.items():
                            v=values[plus]-values[minus]
                            limits=LIMITS[model].get(magnitude)
                            for period,start,end in [('total',0,time[-1]),('arranque',0,reference_start),
                                                     ('intermedio',reference_start,33),('estacionario',33,time[-1])]:
                                t,z=window(time,v,start,end)
                                lower,higher=int(np.argmin(z)),int(np.argmax(z))
                                lo,hi=float(z[lower]),float(z[higher])
                                duration=[None,None]; critical_ns=None
                                key=[phase,case,vdd,run.name,period,row['mos_esquematico'],inst,row['modelo'],magnitude]
                                if limits is not None:
                                    for idx,(bound,side) in enumerate(zip(limits,('inferior','superior'))):
                                        starts,ends=intervals(t,z,bound,above=bool(idx))
                                        widths=ends-starts
                                        duration[idx]=float(sum(widths))
                                        # The breakdown by phase is in the summary. Keep a single copy of each interval.
                                        if period=='total':
                                            outside.writerows(key+[side,bound,a,b,w] for a,b,w in zip(starts,ends,widths))
                                    if magnitude in ('VGS','VDS'):
                                        critical_ns=duration[1] if model=='nfet' else duration[0]
                                elif period=='total':
                                    assert duration==[None,None]
                                total_ns=sum(duration) if limits is not None else None
                                output.append(key+[terminals[plus],terminals[minus],start,end,len(t),
                                                   lo,hi,t[lower],t[higher],max(abs(lo),abs(hi)),
                                                   t[lower] if abs(lo)>abs(hi) else t[higher],
                                                   *(limits or (None,None)),*duration,total_ns,critical_ns])
                                if period in ('total','arranque','estacionario'):
                                    summary[(phase,case,period,inst,magnitude,run.name)]=(lo,hi,total_ns,critical_ns,hi if model=='nfet' else -lo)
    table(UNIT/'RING5_TENSIONES_TERMINALES.csv',
          fields+['nodo_positivo','nodo_negativo','t_inicio_ns','t_fin_ns','muestras_con_bordes','min_V','max_V',
                  't_min_ns','t_max_ns','max_abs_V','t_max_abs_ns','limite_inferior_V','limite_superior_V',
                  'duracion_bajo_ns','duracion_sobre_ns','duracion_fuera_ns','duracion_exceso_polaridad_1p95_ns'],output)
    table(folder/'frecuencia.csv',['fase','caso','vdd_V','metodo_paso','referencia_MHz','medicion_MHz',
                                   'delta_referencia_pct','periodos','inicio_ns','fin_ns','max_paso_real_ps'],freq)
    table(folder/'SHA256_RAW.csv',['archivo_raw','sha256','bytes','puntos','variables_raw','nodos_terminales_distintos_guardados'],rawindex)
    comparisons=[('trap_2ps','trap_1ps'),('trap_1ps','trap_0.5ps'),
                 ('gear_1ps','gear_0.5ps'),('trap_0.5ps','gear_0.5ps')]
    for *key,run in summary:
        if run!='trap_0.5ps':
            continue
        for left,right in comparisons:
            a=summary[(*key,left)]
            b=summary[(*key,right)]
            xmax=max(abs(a[0]-b[0]),abs(a[1]-b[1]))
            dx=b[2]-a[2] if a[2] is not None else None
            signed=b[3]-a[3] if a[3] is not None else None
            agreement=(a[3]>0)==(b[3]>0) if a[3] is not None else None
            quality.append(key+[left,right,xmax,dx,signed,agreement])
    table(folder/'convergencia_terminales.csv',
          ['fase','caso','ventana','mos','magnitud','ref_1','ref_2','mayor_delta_extremos_V',
           'delta_duracion_fuera_ns','delta_duracion_exceso_1p95_ns','acuerdo_exceso_1p95'],quality)


if __name__=='__main__':
    gate('NOR2')
    gate('AND2')
    study_ring()
