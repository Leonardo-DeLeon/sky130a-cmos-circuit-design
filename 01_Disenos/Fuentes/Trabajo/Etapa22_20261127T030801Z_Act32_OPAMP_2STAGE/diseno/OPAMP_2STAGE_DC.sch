v {xschem version=3.4.8RC file_version=1.2}
G {}
K {}
V {}
S {}
E {}
T {Seguidor y barrido de entrada} 0 -110 0 0 0.4 0.4 {}
T {IREF = 4 µA y CL = 100 fF externas al integrado} 0 -78 0 0 0.25 0.25 {}
C {OPAMP_2STAGE.sym} 420 65 0 0 {name=XDUT}
C {lab_pin.sym} 280 35 0 0 {name=l0 lab=VINP}
C {lab_pin.sym} 280 95 0 0 {name=l1 lab=VINN}
C {lab_pin.sym} 560 65 0 1 {name=l2 lab=VOUT}
C {lab_pin.sym} 420 -45 0 0 {name=l3 lab=VDD}
C {lab_pin.sym} 420 175 0 0 {name=l4 lab=0}
C {lab_pin.sym} 280 65 0 0 {name=l5 lab=IREF}
C {vsource.sym} 90 60 0 0 {name=VDD value="1.8"}
C {lab_pin.sym} 90 30 0 1 {name=lVDD0 lab=VDD}
C {lab_pin.sym} 90 90 0 1 {name=lVDD1 lab=0}
C {isource.sym} 90 175 0 0 {name=IREF value="4u"}
C {lab_pin.sym} 90 145 0 1 {name=lIREF0 lab=VDD}
C {lab_pin.sym} 90 205 0 1 {name=lIREF1 lab=IREF}
C {capa.sym} 680 65 0 0 {name=CL value="100f" m=1}
C {lab_pin.sym} 680 35 0 1 {name=lCL0 lab=VOUT}
C {lab_pin.sym} 680 95 0 1 {name=lCL1 lab=0}
C {vsource.sym} 100 296 0 0 {name=VINPUT value="1.03"}
C {lab_pin.sym} 100 266 0 1 {name=lVINPUT0 lab=VINP}
C {lab_pin.sym} 100 326 0 1 {name=lVINPUT1 lab=0}
C {vsource.sym} 310 296 0 0 {name=VFB value="0"}
C {lab_pin.sym} 310 266 0 1 {name=lVFB0 lab=VINN}
C {lab_pin.sym} 310 326 0 1 {name=lVFB1 lab=VOUT}
C {code_shown.sym} 0 390 0 0 {name=BANCO only_toplevel=true value=".lib /usr/local/share/pdk/sky130A/libs.tech/ngspice/sky130.lib.spice tt
.temp 27
.options klu reltol=1e-6 abstol=1e-15 vntol=1e-9
.control
set wr_singlescale
set wr_vecnames
set numdgt=12
op
dc VINPUT 1.03 0.2 -0.005
wrdata dc_descendente.tsv v(vinp) v(vout) i(vdd)
write dc_descendente.raw all
dc VINPUT 1.03 1.65 0.005
wrdata dc.tsv v(vinp) v(vout) i(vdd)
write dc.raw all
quit
.endc"}

T {Ondas de la simulación · Actividad 32} 0 754 0 0 0.5 0.5 {layer=4}
C {devices/launcher.sym} 625 770 0 0 {name=etapa27_load descr="LOAD WAVES" tclcommand="xschem raw_clear; xschem redraw"}
T {DC · Barrido descendente · VINP (V) / VOUT (V)} 0 813 0 0 0.31 0.31 {layer=4}
B 2 0 840 660 1085 {flags=graph
y1=-0.1
y2=1.9
ypos1=-0.1
ypos2=1.9
x1=0.2
x2=1.03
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
rawfile=$netlist_dir/latest/dc_descendente.raw
sim_type=dc
autoload=1}
T {DC · Barrido ascendente · VINP (V) / VOUT (V)} 725 813 0 0 0.31 0.31 {layer=4}
B 2 725 840 1385 1085 {flags=graph
y1=-0.1
y2=1.9
ypos1=-0.1
ypos2=1.9
x1=1.03
x2=1.65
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
node="vout"
rawfile=$netlist_dir/latest/dc.raw
sim_type=dc
autoload=1}
