v {xschem version=3.4.8RC file_version=1.3}
G {}
K {}
V {}
S {}
F {}
E {}
T {Inversor CMOS como amplificador} 0 -140 0 0 0.52 0.52 {}
T {SKY130A TT · 1.8 V · 27 °C} 0 -90 0 0 0.3 0.3 {}
T {Fuentes y carga externas} 0 280 0 0 0.27 0.27 {}
T {DUT de la actividad 1} 335 280 0 0 0.27 0.27 {}
C {inver.sym} 410 130 0 0 {name=xDUT}
N 270 130 290 130 {lab=VIN}
C {lab_pin.sym} 270 130 0 0 {name=l1 lab=VIN}
N 410 10 410 30 {lab=VDD}
C {lab_pin.sym} 410 10 0 0 {name=l2 lab=VDD}
N 410 230 410 250 {lab=0}
C {gnd.sym} 410 250 0 0 {name=g1 lab=0}
N 530 130 600 130 {lab=VOUT}
C {lab_pin.sym} 600 130 0 1 {name=l3 lab=VOUT}
C {vsource.sym} 60 70 0 0 {name=VVDD value=1.8}
C {lab_pin.sym} 60 40 0 0 {name=l4 lab=VDD}
C {gnd.sym} 60 100 0 0 {name=g2 lab=0}
C {vsource.sym} 60 190 0 0 {name=VIN value="DC 'VB' AC 'VAC' SIN('VB' 'VA' 'FTR')" hide_texts=true}
C {lab_pin.sym} 60 160 0 0 {name=l5 lab=VIN}
C {gnd.sym} 60 220 0 0 {name=g3 lab=0}
T {DC + AC + seno} 95 182 0 0 0.22 0.22 {}
C {capa.sym} 685 190 0 0 {name=CLOAD value="'CL'" m=1}
C {lab_pin.sym} 685 160 0 0 {name=l6 lab=VOUT}
C {gnd.sym} 685 220 0 0 {name=g4 lab=0}
C {code_shown.sym} 0 335 0 0 {name=SIM only_toplevel=true value=".lib /usr/local/share/pdk/sky130A/libs.tech/ngspice/sky130.lib.spice tt
.temp 27
.options reltol=1e-7 abstol=1e-15 vntol=1e-9
.param VB=0.8191 VAC=1 VA=0.001 FTR=1e6 CL=10f
.op
.dc VIN 0 1.8 0.0001
.ac dec 100 1k 100G
.tran 1n 8u 0 1n"}

T {Ondas de la simulación · Actividad 27} 0 634 0 0 0.5 0.5 {layer=4}
C {devices/launcher.sym} 625 650 0 0 {name=etapa27_load descr="LOAD WAVES" tclcommand="xschem raw_clear; xschem redraw"}
T {DC · Curva de transferencia · VIN (V) / VOUT (V)} 0 693 0 0 0.31 0.31 {layer=4}
B 2 0 720 660 965 {flags=graph
y1=-0.1
y2=1.9
ypos1=-0.1
ypos2=1.9
x1=0
x2=1.8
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
node="vout"
rawfile=$netlist_dir/latest/TB_INV_AMP.raw
sim_type=dc
autoload=1}
T {AC · Ganancia · Frecuencia (Hz) / Magnitud (dB)} 725 693 0 0 0.31 0.31 {layer=4}
B 2 725 720 1385 965 {flags=graph
y1=-120
y2=45
ypos1=-120
ypos2=45
x1=3
x2=11
divx=10
divy=5
subdivx=1
subdivy=1
unitx=1
unity=1
dataset=-1
logx=1
logy=0
linewidth_mult=1.5
legendmag=1.2
digital=0
color="6"
node="\\"dB(vout); vout db20()\\""
rawfile=$netlist_dir/latest/TB_INV_AMP.raw
sim_type=ac
autoload=1}
T {AC · Fase · Frecuencia (Hz) / Fase (°)} 0 993 0 0 0.31 0.31 {layer=4}
B 2 0 1020 660 1265 {flags=graph
y1=-185
y2=185
ypos1=-185
ypos2=185
x1=3
x2=11
divx=10
divy=5
subdivx=1
subdivy=1
unitx=1
unity=1
dataset=-1
logx=1
logy=0
linewidth_mult=1.5
legendmag=1.2
digital=0
color="4"
node="\\"Fase vout; ph(vout)\\""
rawfile=$netlist_dir/latest/TB_INV_AMP.raw
sim_type=ac
autoload=1}
T {Transitorio · Entrada · Tiempo (s) / Tensión (V)} 725 993 0 0 0.31 0.31 {layer=4}
B 2 725 1020 1385 1265 {flags=graph
y1=0.8175
y2=0.8205
ypos1=0.8175
ypos2=0.8205
x1=0
x2=8e-06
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
node="vin"
rawfile=$netlist_dir/latest/TB_INV_AMP.raw
sim_type=tran
autoload=1}
T {Transitorio · Salida · Tiempo (s) / Tensión (V)} 0 1293 0 0 0.31 0.31 {layer=4}
B 2 0 1320 660 1565 {flags=graph
y1=1.034
y2=1.08
ypos1=1.034
ypos2=1.08
x1=0
x2=8e-06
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
node="vout"
rawfile=$netlist_dir/latest/TB_INV_AMP.raw
sim_type=tran
autoload=1}
