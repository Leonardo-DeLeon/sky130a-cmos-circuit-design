v {xschem version=3.4.8RC file_version=1.3}
G {}
K {}
V {}
S {}
F {}
E {}
T {Influencia de la carga externa en OUT} 0 -140 0 0 0.46 0.46 {}
C {RING5.sym} 250 0 0 0 {name=xosc}
C {lab_pin.sym} 250 -80 0 0 {name=lVDD_250_-80 lab=VDD}
C {lab_pin.sym} 250 80 0 0 {name=l0_250_80 lab=0}
C {lab_pin.sym} 360 0 0 1 {name=lOUT_360_0 lab=OUT}
C {vsource.sym} 30 0 0 0 {name=VVDD value="1.8"}
C {lab_pin.sym} 30 -30 0 0 {name=lVDD_30_-30 lab=VDD}
C {lab_pin.sym} 30 30 0 0 {name=l0_30_30 lab=0}
C {capa.sym} 420 0 0 0 {name=CLOAD value=10f m=1}
C {lab_pin.sym} 420 -30 0 0 {name=lOUT_420_-30 lab=OUT}
C {lab_pin.sym} 420 30 0 0 {name=l0_420_30 lab=0}
C {code_shown.sym} 0 145 0 0 {name=SIM only_toplevel=true value=".lib /usr/local/share/pdk/sky130A/libs.tech/ngspice/sky130.lib.spice tt
.temp 27
.options reltol=1e-5 abstol=1e-13 vntol=1e-7 plotwinsize=0 method=trap
.save v(VDD) v(OUT) i(VVDD) v(xosc.n1) v(xosc.n2) v(xosc.n3) v(xosc.n4) v(xosc.n5)
IARR 0 xosc.n5 PWL(0 0 0.100n 0 0.105n 1u 0.135n 1u 0.140n 0)
.control
alter CLOAD = 1f
tran 2p 55n 0 2p
write carga_1f.raw all
alter CLOAD = 10f
tran 2p 55n 0 2p
write carga_10f.raw all
alter CLOAD = 50f
tran 2p 55n 0 2p
write carga_50f.raw all
alter CLOAD = 100f
tran 2p 55n 0 2p
write carga_100f.raw all
quit
.endc"}

T {Ondas de la simulación · Actividad 33} 0 604 0 0 0.5 0.5 {layer=4}
C {devices/launcher.sym} 625 620 0 0 {name=etapa27_load descr="LOAD WAVES" tclcommand="xschem raw_clear; xschem redraw"}
T {Transitorio · Carga 1 fF · Tiempo (s) / Tensión (V)} 0 663 0 0 0.31 0.31 {layer=4}
B 2 0 690 660 935 {flags=graph
y1=-0.5
y2=2.3
ypos1=-0.5
ypos2=2.3
x1=4.8e-08
x2=5.5e-08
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
digital=0
color="4"
node="out"
rawfile=$netlist_dir/latest/carga_1f.raw
sim_type=tran
autoload=1}
T {Transitorio · Carga 10 fF · Tiempo (s) / Tensión (V)} 725 663 0 0 0.31 0.31 {layer=4}
B 2 725 690 1385 935 {flags=graph
y1=-0.5
y2=2.3
ypos1=-0.5
ypos2=2.3
x1=4.8e-08
x2=5.5e-08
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
digital=0
color="6"
node="out"
rawfile=$netlist_dir/latest/carga_10f.raw
sim_type=tran
autoload=1}
T {Transitorio · Carga 50 fF · Tiempo (s) / Tensión (V)} 0 963 0 0 0.31 0.31 {layer=4}
B 2 0 990 660 1235 {flags=graph
y1=-0.5
y2=2.3
ypos1=-0.5
ypos2=2.3
x1=4.8e-08
x2=5.5e-08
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
digital=0
color="4"
node="out"
rawfile=$netlist_dir/latest/carga_50f.raw
sim_type=tran
autoload=1}
T {Transitorio · Carga 100 fF · Tiempo (s) / Tensión (V)} 725 963 0 0 0.31 0.31 {layer=4}
B 2 725 990 1385 1235 {flags=graph
y1=-0.5
y2=2.3
ypos1=-0.5
ypos2=2.3
x1=4.8e-08
x2=5.5e-08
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
digital=0
color="6"
node="out"
rawfile=$netlist_dir/latest/carga_100f.raw
sim_type=tran
autoload=1}
