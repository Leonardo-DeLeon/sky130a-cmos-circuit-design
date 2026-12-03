v {xschem version=3.4.8RC file_version=1.3}
G {}
K {}
V {}
S {}
F {}
E {}
T {XOR2_CMOS: TT, 27 C, 1.8 V, carga 10 fF, flancos 100 ps} -500 -340 0 0 0.3 0.3 {}
C {XOR2_CMOS.sym} 100 0 0 0 {name=xDUT}
N -10 -20.0 -50 -20.0 {lab=A}
C {lab_pin.sym} -50 -20.0 0 0 {name=l1 lab=A}
N -10 20.0 -50 20.0 {lab=B}
C {lab_pin.sym} -50 20.0 0 0 {name=l2 lab=B}
N 100 -120 60 -120 {lab=VDD}
C {lab_pin.sym} 60 -120 0 0 {name=l3 lab=VDD}
N 100 120 60 120 {lab=0}
C {lab_pin.sym} 60 120 0 0 {name=l4 lab=0}
N 240 0 200 0 {lab=Y}
C {lab_pin.sym} 200 0 0 0 {name=l5 lab=Y}
C {vsource.sym} -500 0 0 0 {name=VA value="PWL(0 0.0 20n 0.0 20.1n 0.0 40n 0.0 40.1n 1.8 60n 1.8 60.1n 1.8 80n 1.8 80.1n 0.0 100n 0.0 100.1n 0.0 120n 0.0 120.1n 0.0 140n 0.0 140.1n 1.8 160n 1.8 160.1n 0.0 180n 0.0 180.1n 0.0 200n 0.0 200.1n 0.0 220n 0.0 220.1n 1.8 240n 1.8 240.1n 1.8 260n 1.8 260.1n 1.8 280n 1.8 280.1n 1.8 300n 1.8 300.1n 0.0 320n 0.0 320.1n 1.8 340n 1.8 340.1n 1.8 360n 1.8 360.1n 1.8 380n 1.8 380.1n 0.0)"}
N -500 -30 -540 -30 {lab=A}
C {lab_pin.sym} -540 -30 0 0 {name=l6 lab=A}
C {gnd.sym} -500 30 0 0 {name=g0 lab=0}
C {vsource.sym} -500 150 0 0 {name=VB value="PWL(0 0.0 20n 0.0 20.1n 1.8 40n 1.8 40.1n 0.0 60n 0.0 60.1n 1.8 80n 1.8 80.1n 0.0 100n 0.0 100.1n 1.8 120n 1.8 120.1n 0.0 140n 0.0 140.1n 0.0 160n 0.0 160.1n 1.8 180n 1.8 180.1n 0.0 200n 0.0 200.1n 1.8 220n 1.8 220.1n 1.8 240n 1.8 240.1n 0.0 260n 0.0 260.1n 1.8 280n 1.8 280.1n 0.0 300n 0.0 300.1n 0.0 320n 0.0 320.1n 1.8 340n 1.8 340.1n 0.0 360n 0.0 360.1n 1.8 380n 1.8 380.1n 1.8)"}
N -500 120 -540 120 {lab=B}
C {lab_pin.sym} -540 120 0 0 {name=l7 lab=B}
C {gnd.sym} -500 180 0 0 {name=g1 lab=0}
C {vsource.sym} -750 0 0 0 {name=VVDD value=1.8}
N -750 -30 -790 -30 {lab=VDD}
C {lab_pin.sym} -790 -30 0 0 {name=l8 lab=VDD}
C {gnd.sym} -750 30 0 0 {name=gV lab=0}
C {capa.sym} 350 150 0 0 {name=Cload m=1 value=10f}
N 350 120 310 120 {lab=Y}
C {lab_pin.sym} 310 120 0 0 {name=l9 lab=Y}
C {gnd.sym} 350 180 0 0 {name=gC lab=0}
C {code_shown.sym} 650 -300 0 0 {name=SIM only_toplevel=false value=".lib /usr/local/share/pdk/sky130A/libs.tech/ngspice/sky130.lib.spice tt
.temp 27
.control
tran 0.01n 400n
set wr_singlescale
set wr_vecnames
wrdata XOR2_CMOS_waves.txt v(A) v(B) v(Y)
meas tran a0 FIND v(A) AT=10n
meas tran b0 FIND v(B) AT=10n
meas tran y0 FIND v(Y) AT=10n
meas tran a1 FIND v(A) AT=30n
meas tran b1 FIND v(B) AT=30n
meas tran y1 FIND v(Y) AT=30n
meas tran a2 FIND v(A) AT=50n
meas tran b2 FIND v(B) AT=50n
meas tran y2 FIND v(Y) AT=50n
meas tran a3 FIND v(A) AT=70n
meas tran b3 FIND v(B) AT=70n
meas tran y3 FIND v(Y) AT=70n
write XOR2_CMOS_TEST.raw v(a) v(b) v(y)
quit
.endc
.save all
"}

T {Ondas de la simulación · Actividad 06} -500 474 0 0 0.5 0.5 {layer=4}
C {devices/launcher.sym} 125 490 0 0 {name=etapa27_load descr="LOAD WAVES" tclcommand="xschem raw_clear; xschem redraw"}
T {Transitorio · Entradas · Tiempo (s) / Tensión (V)} -500 533 0 0 0.31 0.31 {layer=4}
B 2 -500 560 160 805 {flags=graph
y1=-0.15
y2=1.95
ypos1=0.17
ypos2=0.61
x1=0
x2=4e-07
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
node="a
b"
rawfile=$netlist_dir/latest/XOR2_CMOS_TEST.raw
sim_type=tran
autoload=1}
T {Transitorio · Salidas · Tiempo (s) / Tensión (V)} 225 533 0 0 0.31 0.31 {layer=4}
B 2 225 560 885 805 {flags=graph
y1=-0.15
y2=1.95
ypos1=-0.15
ypos2=1.95
x1=0
x2=4e-07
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
node="y"
rawfile=$netlist_dir/latest/XOR2_CMOS_TEST.raw
sim_type=tran
autoload=1}
