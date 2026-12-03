v {xschem version=3.4.8RC file_version=1.2}
G {}
K {}
V {}
S {}
E {}
T {Transitorio · escalones de VBIAS y de carga} 0 -95 0 0 0.40 0.40 {}
T {VDD, VBIAS y carga externas al DUT} 0 -60 0 0 0.25 0.25 {}
C {CURRENT_SOURCE.sym} 460 140 0 0 {name=xDUT}
C {lab_pin.sym} 330 140 0 0 {name=l1 lab=VBIAS}
C {lab_pin.sym} 590 140 0 1 {name=l2 lab=VOUT}
C {gnd.sym} 460 230 0 0 {name=g1 lab=0}
C {lab_pin.sym} 460 50 0 0 {name=l3 lab=VDD}
C {vsource.sym} 80 50 0 0 {name=VDD value=1.8}
C {lab_pin.sym} 80 20 0 0 {name=l4 lab=VDD}
C {gnd.sym} 80 80 0 0 {name=g2 lab=0}
C {vsource.sym} 80 165 0 0 {name=VBIAS value="PWL(0 .444 20n .444 20.2n .394 40n .394 40.2n .444)"}
C {lab_pin.sym} 80 135 0 0 {name=l5 lab=VBIAS}
C {gnd.sym} 80 195 0 0 {name=g3 lab=0}
C {code_shown.sym} 0 305 0 0 {name=BANCO only_toplevel=true value=".lib /usr/local/share/pdk/sky130A/libs.tech/ngspice/sky130.lib.spice tt
.temp 27
.options klu reltol=1e-7 abstol=1e-15 vntol=1e-9
VIO VOUT load 0
VCAP load cap 0
CLOAD cap 0 10f
VRSET rset 0 PWL(0 60000 60n 60000 60.2n 45000 80n 45000 80.2n 75000 100n 75000 100.2n 500000 120n 500000 120.2n 60000)
BLOAD load 0 I=V(load)/V(rset)
.options method=gear maxord=2 reltol=1e-5 abstol=1e-12 vntol=1e-8
.tran .01n 140n 0 .02n"}

T {Ondas de la simulación · Actividad 31} 0 604 0 0 0.5 0.5 {layer=4}
C {devices/launcher.sym} 625 620 0 0 {name=etapa27_load descr="LOAD WAVES" tclcommand="xschem raw_clear; xschem redraw"}
T {Transitorio · Control · Tiempo (s) / VBIAS (V)} 0 663 0 0 0.31 0.31 {layer=4}
B 2 0 690 660 935 {flags=graph
y1=0.37
y2=0.47
ypos1=0.37
ypos2=0.47
x1=0
x2=1.4e-07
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
node="vbias"
rawfile=$netlist_dir/latest/CURRENT_SOURCE_TRAN.raw
sim_type=tran
autoload=1}
T {Transitorio · Salida · Tiempo (s) / Corriente (A)} 725 663 0 0 0.31 0.31 {layer=4}
B 2 725 690 1385 935 {flags=graph
y1=0
y2=3.2e-05
ypos1=0
ypos2=3.2e-05
x1=0
x2=1.4e-07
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
node="\\"IOUT; i(vio)\\""
rawfile=$netlist_dir/latest/CURRENT_SOURCE_TRAN.raw
sim_type=tran
autoload=1}
