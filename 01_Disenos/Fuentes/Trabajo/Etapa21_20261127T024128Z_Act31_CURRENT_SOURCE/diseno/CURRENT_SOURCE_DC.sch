v {xschem version=3.4.8RC file_version=1.2}
G {}
K {}
V {}
S {}
E {}
T {Barrido de VOUT · I(VCLAMP) positiva hacia la carga} 0 -95 0 0 0.40 0.40 {}
T {VDD, VBIAS y carga externas al DUT} 0 -60 0 0 0.25 0.25 {}
C {CURRENT_SOURCE.sym} 460 140 0 0 {name=xDUT}
C {lab_pin.sym} 330 140 0 0 {name=l1 lab=VBIAS}
C {lab_pin.sym} 590 140 0 1 {name=l2 lab=VOUT}
C {gnd.sym} 460 230 0 0 {name=g1 lab=0}
C {lab_pin.sym} 460 50 0 0 {name=l3 lab=VDD}
C {vsource.sym} 80 50 0 0 {name=VDD value=1.8}
C {lab_pin.sym} 80 20 0 0 {name=l4 lab=VDD}
C {gnd.sym} 80 80 0 0 {name=g2 lab=0}
C {vsource.sym} 80 165 0 0 {name=VBIAS value="0.444"}
C {lab_pin.sym} 80 135 0 0 {name=l5 lab=VBIAS}
C {gnd.sym} 80 195 0 0 {name=g3 lab=0}
C {capa.sym} 700 140 0 0 {name=CLOAD value=10f m=1}
C {lab_pin.sym} 700 110 0 0 {name=l6 lab=VOUT}
C {gnd.sym} 700 170 0 0 {name=g4 lab=0}
C {code_shown.sym} 0 305 0 0 {name=BANCO only_toplevel=true value=".lib /usr/local/share/pdk/sky130A/libs.tech/ngspice/sky130.lib.spice tt
.temp 27
.options klu reltol=1e-7 abstol=1e-15 vntol=1e-9
VCLAMP VOUT 0 .9
.dc VCLAMP 0 1.8 .001 VBIAS .394 .494 .05"}

T {Ondas de la simulación · Actividad 31} 0 604 0 0 0.5 0.5 {layer=4}
C {devices/launcher.sym} 475 640 0 0 {name=etapa27_load descr="LOAD WAVES" tclcommand="xschem raw_clear; xschem redraw"}
T {DC · Cumplimiento · VOUT (V) / IOUT (A)} 0 663 0 0 0.31 0.31 {layer=4}
B 2 0 690 660 935 {flags=graph
y1=-1e-06
y2=2.3e-05
ypos1=-1e-06
ypos2=2.3e-05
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
color="4 6 15"
node="\\"VBIAS .394 V; i(vclamp) %0\\"
\\"VBIAS .444 V; i(vclamp) %1\\"
\\"VBIAS .494 V; i(vclamp) %2\\""
rawfile=$netlist_dir/latest/CURRENT_SOURCE_DC.raw
sim_type=dc
autoload=1}
