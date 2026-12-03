from pathlib import Path
import re,json,math,csv,sys,html
P=Path(__file__).resolve().parent
name=sys.argv[1];p=P/name;amp=name=='OPAMP_1STAGE';trio=name=='CS_TRIODE_LOAD'
def read(f):
 lines=(p/f).read_text().splitlines(); return [[float(x) for x in l.split()] for l in lines[1:] if l.strip()]
def values(f):return {a.strip():float(b) for a,b in re.findall(r'^([^\n=]+)\s*=\s*([-+0-9.eE]+)\s*$',(p/f).read_text(),re.M)}
nodes=values('operating_nodes.txt');raw=values('operating_mos.txt');dev=[]
for n,t in ([('M1','n'),('M2','n'),('M3','p'),('M4','p'),('M5','n'),('M6','n')] if amp else [('M1','n')]+([('M2','p')] if trio else [])):
 d={'name':n,'type':t}
 for par in ['id','gm','gds','gmbs','vth','vdsat','vgs','vds','vbs']:
  d[par]=raw[f'@m.x{n.lower()}.msky130_fd_pr__{t}fet_01v8[{par}]']
 # BSIM reports normalized positive PMOS vgs/vds; also compute external physical voltages
 if not amp: dn,gn,sn=('vout','vin','0') if n=='M1' else ('vout','vload','vdd')
 else: dn,gn,sn={'M1':('nx','vinp','tail'),'M2':('vout','vinn','tail'),'M3':('nx','nx','vdd'),'M4':('vout','nx','vdd'),'M5':('tail','vbias','0'),'M6':('vbias','vbias','0')}[n]
 v=lambda x: 0 if x=='0' else nodes[x]
 d['VGS_external']=v(gn)-v(sn);d['VDS_external']=v(dn)-v(sn)
 d['overdrive']=abs(d['VGS_external'])-abs(d['vth']);d['margin_classic']=abs(d['VDS_external'])-d['overdrive'];d['margin_bsim']=abs(d['VDS_external'])-abs(d['vdsat'])
 d['region']='corte' if d['overdrive']<=0 else ('saturacion' if d['margin_classic']>=0 and d['margin_bsim']>=0 else 'triodo')
 dev.append(d)
ac=read('ac.tsv');tran=read('tran.tsv');dc=read('dc.tsv')
g0=ac[0][1]
def cross(level):
 for a,b in zip(ac,ac[1:]):
  if a[1]>=level>b[1]: return 10**(math.log10(a[0])+(level-a[1])/(b[1]-a[1])*math.log10(b[0]/a[0]))
 return None
sel=[r for r in tran if .002<=r[0]<=.005]
ipp=max(r[1] for r in sel)-min(r[1] for r in sel);opp=max(r[2] for r in sel)-min(r[2] for r in sel)
def phasor(col,k=1):
 out=0j; mean=sum(r[col] for r in sel)/len(sel)
 for a,b in zip(sel,sel[1:]):
  ca=complex(math.cos(2*math.pi*1000*k*a[0]),-math.sin(2*math.pi*1000*k*a[0]));cb=complex(math.cos(2*math.pi*1000*k*b[0]),-math.sin(2*math.pi*1000*k*b[0]))

  out+=((a[col]-mean)*ca+(b[col]-mean)*cb)*(b[0]-a[0])/2
 return out
# remove DC before harmonic integration, use integer three periods
zin,zout=phasor(1),phasor(2);ratio=zout/zin
log=(p/'simulation.log').read_text()
th=re.search(r'THD:\s*([0-9.eE+-]+)',log)
calc=dev[0]['gm']/(dev[1]['gds']+dev[3]['gds']) if amp else -dev[0]['gm']/(1/20000+dev[0]['gds'] if not trio else dev[0]['gds']+dev[1]['gds'])
r={'circuit':name,'vout':nodes['vout'],'supply_current':-nodes['vdd#branch'],'gain_db':g0,'gain_vv':10**(g0/20)*(1 if amp else -1),'gain_calculated':calc,'bandwidth_hz':cross(g0-3.01029995664),'unity_hz':cross(0),'tran_pp_gain':opp/ipp,'tran_phase_deg':math.degrees(math.atan2(ratio.imag,ratio.real)),'thd_percent':float(th.group(1)) if th else None,'mos':dev,'nodes':nodes}
assert all(d['region']==('triodo' if trio and d['name']=='M2' else 'saturacion') for d in dev),dev
assert all(math.isfinite(x) for row in ac+tran for x in row)
assert abs(r['tran_pp_gain']/abs(r['gain_vv'])-1)<.05
(p/'resultados.json').write_text(json.dumps(r,indent=2))
with (p/'transistores.csv').open('w',newline='') as f:
 w=csv.DictWriter(f,fieldnames=list(dev[0]));w.writeheader();w.writerows(dev)
def plot(filename,title,panels):
 W,H=1100,160+270*len(panels);a=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">','<rect width="100%" height="100%" fill="#f6f8fc"/>',f'<text x="80" y="40" font-family="sans-serif" font-size="25" fill="#152742">{html.escape(title)}</text>','<text x="80" y="70" font-family="sans-serif" font-size="15">SKY130A TT | VDD=1.8 V | T=27 C | CL=1 pF | Datos de Ngspice</text>']
 for j,(ylabel,xx,ys,xlabel,logx) in enumerate(panels):
  yy=120+j*270;xs=[math.log10(v) if logx else v for v in xx];xmin,xmax=min(xs),max(xs);ymin=min(min(y) for _,y in ys);ymax=max(max(y) for _,y in ys);pad=(ymax-ymin)*.1 or 1; ymin-=pad;ymax+=pad
  X=lambda v:90+900*(v-xmin)/(xmax-xmin);Y=lambda v:yy+190-190*(v-ymin)/(ymax-ymin)
  a+=[f'<text x="90" y="{yy-15}" font-family="sans-serif" font-size="17">{html.escape(ylabel)}</text>']
  for k in range(6):
   v=ymin+(ymax-ymin)*k/5;y=Y(v);a+=[f'<path d="M90 {y} H990" stroke="#d4dbe6"/>',f'<text x="80" y="{y+5}" text-anchor="end" font-family="sans-serif" font-size="12">{v:.4g}</text>']
   u=xmin+(xmax-xmin)*k/5;x=X(u);label=f'1e{u:.1f}' if logx else f'{u:.4g}';a+=[f'<text x="{x}" y="{yy+212}" text-anchor="middle" font-family="sans-serif" font-size="12">{label}</text>']
  for k,(label,vals) in enumerate(ys):
   color=['#1769bb','#d25124','#1b8567'][k];step=max(1,len(xs)//3500);pts=' '.join(f'{X(xs[i]):.2f},{Y(vals[i]):.2f}' for i in range(0,len(xs),step))
   a+=[f'<polyline points="{pts}" fill="none" stroke="{color}" stroke-width="1.8"/>',f'<text x="{680+k*160}" y="{yy-15}" fill="{color}" font-family="sans-serif" font-size="14">{label}</text>']
  a+=[f'<text x="540" y="{yy+239}" text-anchor="middle" font-family="sans-serif" font-size="14">{xlabel}</text>']
 a+=['</svg>'];(p/filename).write_text('\n'.join(a))
plot('ac.svg',name+' | Respuesta en frecuencia',[('Magnitud (dB)',[r[0] for r in ac],[('Ganancia',[r[1] for r in ac])],'Frecuencia (Hz)',True),('Fase (grados)',[r[0] for r in ac],[('Fase',[r[2] for r in ac])],'Frecuencia (Hz)',True)])
plot('transitorio.svg',name+' | Entrada y salida',[('Entrada diferencial (mV)' if amp else 'Entrada (V)',[r[0]*1e3 for r in sel],[('Entrada',[r[1]*(1000 if amp else 1) for r in sel])],'Tiempo (ms)',False),('Salida (V)',[r[0]*1e3 for r in sel],[('VOUT',[r[2] for r in sel])],'Tiempo (ms)',False)])
plot('dc.svg',name+' | Caracteristica DC',[('Salida (V)',[r[0] for r in dc],[('VOUT',[r[-1] for r in dc])],'Voltaje diferencial (V)' if amp else 'Voltaje de gate (V)',False)])
print(json.dumps({k:v for k,v in r.items() if k not in ['mos','nodes']},indent=2))

