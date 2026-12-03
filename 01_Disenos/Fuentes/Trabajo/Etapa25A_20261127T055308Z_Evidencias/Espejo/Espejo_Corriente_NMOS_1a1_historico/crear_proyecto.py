from pathlib import Path
import subprocess, os, json, re, shutil, resource
ROOT=Path(__file__).resolve().parent
os.chdir(ROOT)
resource.setrlimit(resource.RLIMIT_NOFILE,(1024,1024))
PDK=Path('/usr/local/share/pdk/sky130A')
for d in ['logs','resultados','scripts','tecnologia','simulaciones']:
    (ROOT/d).mkdir(exist_ok=True)
def run(args,log):
    p=subprocess.run(args,text=True,stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
    (ROOT/'logs'/log).write_text(p.stdout)
    print(log,p.returncode,p.stdout[-1800:])
    if p.returncode: raise RuntimeError(log)
    return p.stdout

# Configuracion local: no altera la configuracion personal de ninguna herramienta.
(ROOT/'.spiceinit').write_text('set ngbehavior=hsa\nset no_auto_gnd\n')
(ROOT/'xschemrc').write_text(f'source {PDK}/libs.tech/xschem/xschemrc\nappend XSCHEM_LIBRARY_PATH :[file dirname [info script]]\n')
head='v {xschem version=3.4.8RC file_version=1.2}\nG {}\nK {}\nV {}\nS {}\nE {}\n'
s=head+'T {Espejo NMOS 1:1 | SKY130A | W=4 um, L=2 um} 180 50 0 0 0.4 0.4 {}\n'
def wire(x1,y1,x2,y2): return f'N {x1} {y1} {x2} {y2} {{}}\n'
def lab(x,y,name,i): return f'C {{devices/lab_pin.sym}} {x} {y} 0 0 {{name=l{i} sig_type=std_logic lab={name}}}\n'
for i,x in enumerate([300,700],1):
    s+=f'C {{sky130_fd_pr/nfet_01v8.sym}} {x} 300 0 0 {{name=M{i} W=4 L=2 nf=1 mult=1 ad=1.16 as=1.16 pd=8.58 ps=8.58 nrd=0.0725 nrs=0.0725 sa=0 sb=0 sd=0 model=nfet_01v8 spiceprefix=X}}\n'
    s+=wire(x+20,330,x+20,420)+wire(x+20,300,x+80,300)+wire(x+80,300,x+80,420)+wire(x+20,420,x+80,420)
s+=wire(320,420,720,420)
s+=wire(280,300,240,300)+wire(240,300,240,200)+wire(240,200,320,200)+wire(320,200,320,270)
s+=wire(320,200,640,200)+wire(640,200,640,300)+wire(640,300,680,300)
s+=wire(320,200,320,140)+wire(720,270,720,140)
for x,y,name,typ in [(320,140,'IREF','iopin'),(720,140,'ID2','iopin'),(520,420,'GND','iopin')]:
    s+=f'C {{devices/{typ}.sym}} {x} {y} 0 0 {{name=p{name} lab={name}}}\n'
s+='T {M1: drenador = compuerta\nM2: salida de corriente (sumidero)\nFuentes y cuerpos conectados a GND} 180 490 0 0 0.3 0.3 {}\n'
(ROOT/'espejo_corriente.sch').write_text(s)
sym=head.replace('K {}','K {type=subcircuit\nformat="@name @pinlist @symname"\ntemplate="name=X1"}')
sym+='B 4 -80 -50 80 50 {}\nT {Espejo NMOS} -70 -10 0 0 0.22 0.22 {}\nT {@name} -80 -75 0 0 0.2 0.2 {}\n'
for i,(x,y,name) in enumerate([(-100,0,'IREF'),(100,0,'ID2'),(0,70,'GND')]):
    sym+=f'B 5 {x-2.5} {y-2.5} {x+2.5} {y+2.5} {{name={name} dir=inout}}\n'
    sym+=f'L 4 {x} {y} {max(-80,min(80,x))} {min(50,y)} {{}}\n'
    sym+=f'T {{{name}}} {x-15} {y-25} 0 0 0.18 0.18 {{}}\n'
(ROOT/'espejo_corriente.sym').write_text(sym)
t=head+'T {Banco de pruebas | 1.8 V | IREF=20 uA | VOUT=0.9 V} 100 40 0 0 0.4 0.4 {}\n'
t+='C {espejo_corriente.sym} 500 300 0 0 {name=XDUT}\n'
t+=wire(400,300,280,300)+wire(280,300,280,230)+wire(600,300,760,300)+wire(760,300,760,330)
t+='C {devices/isource.sym} 280 200 0 0 {name=IREF value=20u}\n'+wire(280,170,280,120)+lab(280,120,'VDD',1)
t+='C {devices/vsource.sym} 760 360 0 0 {name=VOUT value=0.9}\n'+wire(760,390,760,460)+lab(760,460,'0',2)
t+=wire(500,370,500,460)+lab(500,460,'0',3)+lab(280,300,'IREF',4)+lab(760,300,'ID2',5)
t+='C {devices/vsource.sym} 120 200 0 0 {name=VDD value=1.8}\n'+wire(120,170,120,120)+lab(120,120,'VDD',6)+wire(120,230,120,300)+lab(120,300,'0',7)
t+=f'C {{devices/code_shown.sym}} 100 540 0 0 {{name=MODELOS only_toplevel=false value=".lib {PDK}/libs.tech/ngspice/sky130.lib.spice tt\n.temp 27"}}\n'
t+='C {devices/code_shown.sym} 100 650 0 0 {name=SIM only_toplevel=false value=".control\nop\nprint v(IREF) v(ID2) -i(VOUT)\ndc VOUT 0 1.8 0.01\nplot -i(VOUT)\n.endc"}\n'
(ROOT/'tb_espejo_corriente.sch').write_text(t)
for name in ['espejo_corriente','tb_espejo_corriente']:
    run(['xschem','--rcfile',str(ROOT/'xschemrc'),'-n','-s','-x','-q','-o',str(ROOT),'-N',name+'.spice',str(ROOT/(name+'.sch'))],name+'_xschem.log')
p=ROOT/'espejo_corriente.spice'
p.write_text(re.sub(r'^\*\*\.(subckt|ends)',r'.\1',p.read_text(),flags=re.M))

# Layout plano. Unidad de coordenadas=0.005 um; W=800u y L=400u.
layers={}
def rect(l,*r): layers.setdefault(l,[]).append(r)
for off in [0,1200]:
    rect('ndiff',off,0,off+600,800)
    rect('poly',off+100,-180,off+500,840)
    for x in [off+30,off+536]:
        rect('metal1',x-10,30,x+44,800)
        for y in [80,280,480,680]:
            rect('ndiffc',x,y,x+34,y+34)
            rect('locali',x,y-16,x+34,y+50)
            rect('viali',x,y,x+34,y+34)
    rect('metal1',off+20,760,off+74,1040)
    rect('polycont',off+283,-137,off+317,-103)
    rect('locali',off+283,-153,off+317,-87)
    rect('viali',off+283,-137,off+317,-103)
rect('metal1',270,-153,1530,-87)
rect('metal1',526,-153,580,100)
for x in [-200,1900]:
    rect('psubdiff',x,250,x+100,550)
    rect('metal1',x+20,270,x+80,1040)
    for y in [280,460]:
        rect('psubdiffcont',x+33,y,x+67,y+34)
        rect('locali',x+33,y-16,x+67,y+50)
        rect('viali',x+33,y,x+67,y+34)
rect('metal1',-180,980,1980,1040)
labels=[('metal1',270,-153,330,-87,'IREF'),('metal1',1726,740,1780,800,'ID2'),('metal1',800,980,900,1040,'GND')]
mag='magic\ntech sky130A\nmagscale 1 2\ntimestamp 0\n'
for l,rs in layers.items(): mag+='<< '+l+' >>\n'+''.join('rect '+' '.join(map(str,r))+'\n' for r in rs)
mag+='<< labels >>\n'
for i,(l,a,b,c,d,n) in enumerate(labels,1): mag+=f'rlabel {l} {a} {b} {c} {d} 0 {n}\nport {i} nsew\n'
mag+='<< end >>\n'
(ROOT/'espejo_corriente.mag').write_text(mag)
tcl='''load espejo_corriente
drc on
drc style drc(full)
select top cell
box values -1000 -1000 3000 2000
drc check
drc catchup
puts "DRC_COUNT=[drc list count total]"
puts "DRC_DETAILS=[drc listall why]"
save espejo_corriente
extract all
ext2spice lvs
ext2spice -o espejo_corriente_extraido.spice
ext2spice cthresh 0
ext2spice -o espejo_corriente_post.spice
gds write espejo_corriente.gds
quit -noprompt
'''
(ROOT/'scripts/verificar.tcl').write_text(tcl)
run(['magic','-dnull','-noconsole','-rcfile',str(PDK/'libs.tech/magic/sky130A.magicrc'),'scripts/verificar.tcl'],'magic.log')
run(['netgen','-batch','lvs','espejo_corriente_extraido.spice espejo_corriente','espejo_corriente.spice espejo_corriente',str(PDK/'libs.tech/netgen/sky130A_setup.tcl'),'logs/lvs.out'],'netgen.log')
for pattern in ['*.lyp','*.lyt']:
    for f in (PDK/'libs.tech/klayout').rglob(pattern):
        shutil.copy2(f,ROOT/'tecnologia'/f.name)
print((ROOT/'espejo_corriente_extraido.spice').read_text())
