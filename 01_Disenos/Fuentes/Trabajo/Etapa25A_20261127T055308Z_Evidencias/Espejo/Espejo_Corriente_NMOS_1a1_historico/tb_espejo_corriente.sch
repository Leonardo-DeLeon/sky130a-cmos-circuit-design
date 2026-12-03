v {xschem version=3.4.8RC file_version=1.2}
G {}
K {}
V {}
S {}
E {}
T {Banco de pruebas | 1.8 V | IREF=20 uA | VOUT=0.9 V} 100 40 0 0 0.4 0.4 {}
C {espejo_corriente.sym} 500 300 0 0 {name=XDUT}
N 400 300 280 300 {}
N 280 300 280 230 {}
N 600 300 760 300 {}
N 760 300 760 330 {}
C {devices/isource.sym} 280 200 0 0 {name=IREF value=20u}
N 280 170 280 120 {}
C {devices/lab_pin.sym} 280 120 0 0 {name=l1 sig_type=std_logic lab=VDD}
C {devices/vsource.sym} 760 360 0 0 {name=VOUT value=0.9}
N 760 390 760 460 {}
C {devices/lab_pin.sym} 760 460 0 0 {name=l2 sig_type=std_logic lab=0}
N 500 370 500 460 {}
C {devices/lab_pin.sym} 500 460 0 0 {name=l3 sig_type=std_logic lab=0}
C {devices/lab_pin.sym} 280 300 0 0 {name=l4 sig_type=std_logic lab=IREF}
C {devices/lab_pin.sym} 760 300 0 0 {name=l5 sig_type=std_logic lab=ID2}
C {devices/vsource.sym} 120 200 0 0 {name=VDD value=1.8}
N 120 170 120 120 {}
C {devices/lab_pin.sym} 120 120 0 0 {name=l6 sig_type=std_logic lab=VDD}
N 120 230 120 300 {}
C {devices/lab_pin.sym} 120 300 0 0 {name=l7 sig_type=std_logic lab=0}
C {devices/code_shown.sym} 100 540 0 0 {name=MODELOS only_toplevel=false value=".lib /usr/local/share/pdk/sky130A/libs.tech/ngspice/sky130.lib.spice tt
.temp 27"}
C {devices/code_shown.sym} 100 650 0 0 {name=SIM only_toplevel=false value=".control
op
let iout=-i(VOUT)
print v(IREF) v(ID2) iout
dc VOUT 0 1.8 0.005
let iout=-i(VOUT)
set wr_singlescale
set wr_vecnames
wrdata resultados/tb_interactivo_dc.txt v(IREF) iout
write tb_espejo_corriente.raw i(vout) v(iref) v(id2)
quit
.endc"}

T {Ondas de la simulación · Actividad 30} 0 944 0 0 0.5 0.5 {layer=4}
C {devices/launcher.sym} 625 960 0 0 {name=etapa27_load descr="LOAD WAVES" tclcommand="xschem raw_clear; xschem redraw"}
T {DC · Corriente de salida · VOUT (V) / Corriente (A)} 0 1003 0 0 0.31 0.31 {layer=4}
B 2 0 1030 660 1275 {flags=graph
y1=-1e-06
y2=3e-05
ypos1=-1e-06
ypos2=3e-05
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
node="\\"IOUT; i(vout) -1 *\\""
rawfile=$netlist_dir/latest/tb_espejo_corriente.raw
sim_type=dc
autoload=1}
T {DC · Polarización · VOUT (V) / Tensión (V)} 725 1003 0 0 0.31 0.31 {layer=4}
B 2 725 1030 1385 1275 {flags=graph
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
color="6 15"
node="iref
id2"
rawfile=$netlist_dir/latest/tb_espejo_corriente.raw
sim_type=dc
autoload=1}
