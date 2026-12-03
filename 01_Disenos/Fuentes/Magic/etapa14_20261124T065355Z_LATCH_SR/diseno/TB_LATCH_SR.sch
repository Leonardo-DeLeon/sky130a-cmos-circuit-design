v {xschem version=3.4.8RC file_version=1.3}
G {}
K {}
V {}
S {}
F {}
E {}
T {Banco transitorio del Latch SR} 0 -200 0 0 0.45 0.45 {}
T {SKY130A TT, 1.8 V, 27 °C y 10 fF por salida} 0 -145 0 0 0.26 0.26 {}
C {vsource.sym} 80 40 0 0 {name=VS value="PWL(0 0 1020n 0 1020.1n 1.8 1030n 1.8 1030.1n 0 2140n 0 2140.1n 1.8 2150n 1.8 2150.1n 0 2360n 0 2360.1n 1.8 2370n 1.8 2370.1n 0 2470n 0 2470.1n 1.8 2480n 1.8 2480.1n 0)" hide_texts=true}
C {vsource.sym} 80 180 0 0 {name=VR value="PWL(0 0 10n 0 10.1n 1.8 20n 1.8 20.1n 0 2030n 0 2030.1n 1.8 2040n 1.8 2040.1n 0 2250n 0 2250.1n 1.8 2260n 1.8 2260.1n 0 2360n 0 2360.1n 1.8 2370n 1.8 2370.1n 0 2500n 0 2500.1n 1.8 2510n 1.8 2510.1n 0)" hide_texts=true}
C {vsource.sym} 80 320 0 0 {name=VP value=1.8}
C {lab_pin.sym} 80 10 0 0 {name=l1 lab=S}
C {lab_pin.sym} 80 150 0 0 {name=l2 lab=R}
C {lab_pin.sym} 80 290 0 0 {name=l3 lab=VDD}
C {gnd.sym} 80 70 0 0 {name=g1 lab=0}
C {gnd.sym} 80 210 0 0 {name=g2 lab=0}
C {gnd.sym} 80 350 0 0 {name=g3 lab=0}
C {LATCH_SR.sym} 450 180 0 0 {name=xDUT}
C {lab_pin.sym} 330 160 0 0 {name=l4 lab=S}
C {lab_pin.sym} 330 200 0 0 {name=l5 lab=R}
C {lab_pin.sym} 450 80 0 0 {name=l6 lab=VDD}
C {gnd.sym} 450 280 0 0 {name=g4 lab=0}
N 570 160 650 160 {lab=Q}
N 570 200 760 200 {lab=Qbar}
N 650 160 650 300 {lab=Q}
N 760 200 760 300 {lab=Qbar}
C {lab_pin.sym} 650 160 0 1 {name=l7 lab=Q}
C {lab_pin.sym} 760 200 0 1 {name=l8 lab=Qbar}
C {capa.sym} 650 330 0 0 {name=CQ value=10f m=1}
C {capa.sym} 760 330 0 0 {name=CQB value=10f m=1}
C {gnd.sym} 650 360 0 0 {name=g5 lab=0}
C {gnd.sym} 760 360 0 0 {name=g6 lab=0}
C {code_shown.sym} 0 475 0 0 {name=MODELO only_toplevel=true value=".lib /usr/local/share/pdk/sky130A/libs.tech/ngspice/sky130.lib.spice tt
.temp 27
.options reltol=1e-5 abstol=1e-13 vntol=1e-7
.control
set wr_singlescale
set wr_vecnames
set numdgt=15
save v(s) v(r) v(q) v(qbar)
tran 20p 2550n 0 20p
wrdata ondas.tsv v(s) v(r) v(q) v(qbar)
write TB_LATCH_SR.raw v(s) v(r) v(q) v(qbar)
quit
.endc"}

T {Ondas de la simulación · Actividad 17} 0 774 0 0 0.5 0.5 {layer=4}
C {devices/launcher.sym} 625 790 0 0 {name=etapa27_load descr="LOAD WAVES" tclcommand="xschem raw_clear; xschem redraw"}
T {Transitorio · Entradas · Tiempo (s) / Tensión (V)} 0 833 0 0 0.31 0.31 {layer=4}
B 2 0 860 660 1105 {flags=graph
y1=-0.15
y2=1.95
ypos1=0.17
ypos2=0.61
x1=0
x2=2.55e-06
divx=5
divy=5
subdivx=1
subdivy=1
unitx=1
unity=1
dataset=-1
logx=0
logy=0
linewidth_mult=1.5
legendmag=1.2
digital=1
color="4 6"
node="s
r"
rawfile=$netlist_dir/latest/TB_LATCH_SR.raw
sim_type=tran
autoload=1}
T {Transitorio · Salidas · Tiempo (s) / Tensión (V)} 725 833 0 0 0.31 0.31 {layer=4}
B 2 725 860 1385 1105 {flags=graph
y1=-0.15
y2=1.95
ypos1=0.17
ypos2=0.61
x1=0
x2=2.55e-06
divx=5
divy=5
subdivx=1
subdivy=1
unitx=1
unity=1
dataset=-1
logx=0
logy=0
linewidth_mult=1.5
legendmag=1.2
digital=1
color="6 15"
node="q
qbar"
rawfile=$netlist_dir/latest/TB_LATCH_SR.raw
sim_type=tran
autoload=1}
