from pathlib import Path
import subprocess, os, re, resource
R=Path(__file__).resolve().parent;os.chdir(R)
resource.setrlimit(resource.RLIMIT_NOFILE,(1024,1024))
for suffix,nf,ad,ps in [('1a2',1,2.32,16.58),('1a2_dedos',2,1.16,17.16)]:
    name='espejo_corriente_'+suffix
    s=(R/'espejo_corriente.sch').read_text()
    s=s.replace('name=M2 W=4 L=2 nf=1 mult=1 ad=1.16 as=1.16 pd=8.58 ps=8.58 nrd=0.0725 nrs=0.0725',f'name=M2 W=8 L=2 nf={nf} mult=1 ad={ad} as=2.32 pd={8.58 if nf==2 else 16.58} ps={ps} nrd=0.03625 nrs=0.03625')
    s=s.replace('Espejo NMOS 1:1 | SKY130A | W=4 um, L=2 um',f'Espejo 1:2 | M1=4/2 | M2=8/2 | nf2={nf}')
    (R/(name+'.sch')).write_text(s)
    (R/(name+'.sym')).write_text((R/'espejo_corriente.sym').read_text())
    tb=(R/'tb_espejo_corriente.sch').read_text().replace('espejo_corriente.sym',name+'.sym')
    (R/('tb_'+name+'.sch')).write_text(tb)
    p=subprocess.run(['xschem','--rcfile','xschemrc','-n','-s','-x','-q','-o',str(R),'-N','tb_'+name+'.spice','tb_'+name+'.sch'],capture_output=True,text=True)
    (R/'logs'/('xschem_'+suffix+'.log')).write_text(p.stdout+p.stderr)
    assert p.returncode==0
    actual=(R/('tb_'+name+'.spice')).read_text()
    # Contraste de los parametros usados por el esquema con el banco automatizado.
    sim=(R/'simulaciones'/('ratio_'+suffix.replace('1a2','1a2')+'.spice')).read_text()
    def mos(text):
        text=re.sub(r'\n\+\s*',' ',text)
        return [l.strip() for l in text.splitlines() if l.startswith(('XM1 ','XM2 '))]
    assert mos(actual)==mos(sim),(mos(actual),mos(sim))
    print(name,'netlist verificado contra simulacion')
# Banco principal: exportacion de resultados ademas de la grafica interactiva.
for path in R.glob('tb_*.sch'):
    t=path.read_text().replace('plot -i(VOUT)','let iout=-i(VOUT)\nset wr_singlescale\nset wr_vecnames\nwrdata resultados/tb_interactivo_dc.txt v(IREF) iout\nif $?batchmode\nelse\nplot iout\nend')
    path.write_text(t)
for name in ['espejo_corriente','tb_espejo_corriente']:
    command=f'xschem print svg resultados/{name}.svg 1600 1100 50 0 1050 {1050 if name.startswith("tb") else 600}'
    p=subprocess.run(['xschem','--rcfile','xschemrc','-x','-q','--command',command,name+'.sch'],capture_output=True,text=True)
    (R/'logs'/('render_'+name+'.log')).write_text(p.stdout+p.stderr)
    assert p.returncode==0
