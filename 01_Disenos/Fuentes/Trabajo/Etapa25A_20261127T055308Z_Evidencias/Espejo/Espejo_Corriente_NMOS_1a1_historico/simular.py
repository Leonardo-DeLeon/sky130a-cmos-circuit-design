from pathlib import Path
import os, subprocess, re, json, csv, resource, sys
ROOT=Path(__file__).resolve().parent
os.chdir(ROOT)
resource.setrlimit(resource.RLIMIT_NOFILE,(1024,1024))
PDK='/usr/local/share/pdk/sky130A'
def simulate(name,net,iref=20,corner='tt',temp=27,post=False):
    m1='m.xdut.x1.msky130_fd_pr__nfet_01v8' if post else 'm.xdut.xm1.msky130_fd_pr__nfet_01v8'
    m2='m.xdut.x0.msky130_fd_pr__nfet_01v8' if post else 'm.xdut.xm2.msky130_fd_pr__nfet_01v8'
    control=['op','let vg=v(iref)','let vo=v(id2)','let io=-i(VOUT)']
    for prefix,device in [('m1',m1),('m2',m2)]:
        for prop in ['vgs','vds','vth','vdsat','id','gm','gds']:
            control.append(f'let {prefix}_{prop}=@{device}[{prop}]')
    control+=['print vg vo io '+' '.join(f'{m}_{p}' for m in ['m1','m2'] for p in ['vgs','vds','vth','vdsat','id','gm','gds']),
              'set wr_singlescale','set wr_vecnames','dc VOUT 0 1.8 0.005',
              'let iout=-i(VOUT)',f'wrdata resultados/{name}_dc.txt v(iref) iout',
              'alter VOUT 0.9',
              'tran 0.02n 50n','let iout=-i(VOUT)',f'wrdata resultados/{name}_tran.txt v(iref) iout','quit']
    deck=f'* {name}: SKY130A real, {corner}, {temp} C\n.lib {PDK}/libs.tech/ngspice/sky130.lib.spice {corner}\n'+net+f'\n.temp {temp}\nVDD vdd 0 1.8\nIREF vdd iref DC {iref}u PWL(0 {iref/2}u 10n {iref/2}u 10.1n {iref}u 50n {iref}u)\nVOUT id2 0 0.9\nXDUT iref id2 0 espejo_corriente\n.control\n'+'\n'.join(control)+'\n.endc\n.end\n'
    (ROOT/f'simulaciones/{name}.spice').write_text(deck)
    p=subprocess.run(['ngspice','-b',f'simulaciones/{name}.spice'],text=True,stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
    (ROOT/f'logs/{name}.log').write_text(p.stdout)
    vals={k:float(v) for k,v in re.findall(r'^([a-z0-9_]+)\s*=\s*([-+\d.eE]+)',p.stdout,re.M)}
    if p.returncode or 'io' not in vals or re.search(r'Error:|no such|unknown parameter',p.stdout,re.I):
        print(p.stdout[-6000:]); raise RuntimeError(name)
    vals.update(name=name,iref_uA=iref,corner=corner,temp_C=temp,post=post)
    vals['error_pct']=(vals['io']/(iref*1e-6*(2 if name.startswith('ratio') else 1))-1)*100
    for m in ['m1','m2']:
        vals[m+'_margin_square_V']=vals[m+'_vds']-(vals[m+'_vgs']-vals[m+'_vth'])
        vals[m+'_margin_bsim_V']=vals[m+'_vds']-vals[m+'_vdsat']
    print(name,'VG',vals['vg'],'ID2_uA',vals['io']*1e6,'error%',vals['error_pct'])
    return vals
ref=(ROOT/'espejo_corriente.spice').read_text()
ref=re.sub(r'^\.end\s*$', '', ref, flags=re.M)
post=(ROOT/'espejo_corriente_post.spice').read_text()
results=[] if '--extra' not in sys.argv else json.loads((ROOT/'resultados/op.json').read_text())
if '--extra' not in sys.argv:
    for i in [5,10,20,40,80]: results.append(simulate(f'pre_{i}u',ref,i))
ratio=ref.replace('XM2 ID2 IREF GND GND sky130_fd_pr__nfet_01v8 L=2 W=4','XM2 ID2 IREF GND GND sky130_fd_pr__nfet_01v8 L=2 W=8')
ratio=ratio.replace('W=8 nf=1 ad=1.16 as=1.16 pd=8.58 ps=8.58 nrd=0.0725 nrs=0.0725','W=8 nf=1 ad=2.32 as=2.32 pd=16.58 ps=16.58 nrd=0.03625 nrs=0.03625')
if '--extra' not in sys.argv:
    results.append(simulate('ratio_1a2',ratio))
    results.append(simulate('post_20u',post,post=True))
    for corner in ['ss','ff','sf','fs']:
        results.append(simulate(f'pre_{corner}',ref,corner=corner))
fingers=ratio.replace('W=8 nf=1 ad=2.32 as=2.32 pd=16.58 ps=16.58','W=8 nf=2 ad=1.16 as=2.32 pd=8.58 ps=17.16')
results=[r for r in results if r['name']!='ratio_1a2_dedos']
results.append(simulate('ratio_1a2_dedos',fingers))
for r in results:
    r['ratio_ideal']=2 if r['name'].startswith('ratio') else 1
    r['error_pct']=(r['io']/(r['iref_uA']*1e-6*r['ratio_ideal'])-1)*100
(ROOT/'resultados/op.json').write_text(json.dumps(results,indent=2))
with (ROOT/'resultados/op.csv').open('w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(results[0]));w.writeheader();w.writerows(results)
assert all(r[m+'_margin_square_V']>=0 and r[m+'_margin_bsim_V']>=0 for r in results for m in ['m1','m2'])
assert all(abs(r['m1_vgs']-r['m2_vgs'])<1e-6 for r in results)
print('OP: saturacion y VGS iguales verificadas en todos los casos.')
