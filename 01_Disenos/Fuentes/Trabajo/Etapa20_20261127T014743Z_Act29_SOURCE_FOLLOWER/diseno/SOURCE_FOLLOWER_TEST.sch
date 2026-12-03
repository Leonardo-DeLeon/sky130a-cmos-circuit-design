v {xschem version=3.4.8RC file_version=1.2}
G {}
K {}
V {}
S {}
E {}
T {Banco analógico · Seguidor NMOS con sumidero NMOS} 0 -140 0 0 0.42 0.42 {}
T {SKY130A TT · 1.8 V · 27 °C · Carga nominal 10 fF} 0 -85 0 0 0.28 0.28 {}
C {SOURCE_FOLLOWER.sym} 460 140 0 0 {name=xDUT}
C {lab_pin.sym} 330 140 0 0 {name=l1 lab=VIN}
C {lab_pin.sym} 590 140 0 1 {name=l2 lab=VOUT}
C {gnd.sym} 460 230 0 0 {name=g1 lab=0}
C {vsource.sym} 80 50 0 0 {name=VVDD value=1.8}
C {lab_pin.sym} 80 20 0 0 {name=l3 lab=VDD}
C {gnd.sym} 80 80 0 0 {name=g2 lab=0}
C {vsource.sym} 80 160 0 0 {name=VIN value="DC 'VB' AC 'VAC' SIN('VB' 'VA' 'FTR')" hide_texts=true}
C {lab_pin.sym} 80 130 0 0 {name=l4 lab=VIN}
C {gnd.sym} 80 190 0 0 {name=g3 lab=0}
T {Vin DC + AC + seno} 110 154 0 0 0.22 0.22 {}
C {capa.sym} 720 165 0 0 {name=CLOAD value="'CL'" m=1}
C {lab_pin.sym} 720 135 0 0 {name=l5 lab=VOUT}
C {gnd.sym} 720 195 0 0 {name=g4 lab=0}
C {lab_pin.sym} 460 50 0 0 {name=l6 lab=VDD}
C {lab_pin.sym} 330 100 0 0 {name=l7 lab=VBIAS}
C {vsource.sym} 80 275 0 0 {name=VBIAS value="'VP'"}
C {lab_pin.sym} 80 245 0 0 {name=l8 lab=VBIAS}
C {gnd.sym} 80 305 0 0 {name=g5 lab=0}
C {code_shown.sym} 0 365 0 0 {name=SIM only_toplevel=true value=".lib /usr/local/share/pdk/sky130A/libs.tech/ngspice/sky130.lib.spice tt
.temp 27
.options klu itl1=1000 itl2=1000 reltol=1e-7 abstol=1e-15 vntol=1e-9
.param VB=1.35 VP=0.75 VAC=1 VA=0.001 FTR=1e6 CL=10f
.op
.dc VIN 0 1.8 0.001
.ac dec 100 1k 100G
.tran 1n 8u 0 1n"}

T {Ondas de la simulación · Actividad 29} 0 664 0 0 0.5 0.5 {layer=4}
C {devices/launcher.sym} 625 680 0 0 {name=etapa27_load descr="LOAD WAVES" tclcommand="xschem raw_clear; xschem redraw"}
T {DC · Curva de transferencia · VIN (V) / VOUT (V)} 0 723 0 0 0.31 0.31 {layer=4}
B 2 0 750 660 995 {flags=graph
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
rawfile=$netlist_dir/latest/SOURCE_FOLLOWER_TEST.raw
sim_type=dc
autoload=1}
T {AC · Ganancia · Frecuencia (Hz) / Magnitud (dB)} 725 723 0 0 0.31 0.31 {layer=4}
B 2 725 750 1385 995 {flags=graph
y1=-85
y2=10
ypos1=-85
ypos2=10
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
rawfile=$netlist_dir/latest/SOURCE_FOLLOWER_TEST.raw
sim_type=ac
autoload=1}
T {AC · Fase · Frecuencia (Hz) / Fase (°)} 0 1023 0 0 0.31 0.31 {layer=4}
B 2 0 1050 660 1295 {flags=graph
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
rawfile=$netlist_dir/latest/SOURCE_FOLLOWER_TEST.raw
sim_type=ac
autoload=1}
T {Transitorio · Entrada · Tiempo (s) / Tensión (V)} 725 1023 0 0 0.31 0.31 {layer=4}
B 2 725 1050 1385 1295 {flags=graph
y1=1.3485
y2=1.3515
ypos1=1.3485
ypos2=1.3515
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
rawfile=$netlist_dir/latest/SOURCE_FOLLOWER_TEST.raw
sim_type=tran
autoload=1}
T {Transitorio · Salida · Tiempo (s) / Tensión (V)} 0 1323 0 0 0.31 0.31 {layer=4}
B 2 0 1350 660 1595 {flags=graph
y1=0.5701
y2=0.5722
ypos1=0.5701
ypos2=0.5722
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
rawfile=$netlist_dir/latest/SOURCE_FOLLOWER_TEST.raw
sim_type=tran
autoload=1}
