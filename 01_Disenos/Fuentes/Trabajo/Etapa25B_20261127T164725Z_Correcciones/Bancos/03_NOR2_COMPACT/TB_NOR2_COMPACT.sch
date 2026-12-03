v {xschem version=3.4.8RC file_version=1.3}
G {}
K {}
V {}
S {}
F {}
E {}
T {Actividad 3  |  NOR2_COMPACT} -640 -380 0 0 0.55 0.55 {}
T {Z = NOT(A OR B)  |  TT, 1.8 V, 27 °C, 10 fF por salida} -640 -333 0 0 0.28 0.28 {}
T {Estímulos editables en cada fuente} -640 -275 0 0 0.25 0.25 {}
T {DUT definitivo} -40 -275 0 0 0.25 0.25 {}
T {Cargas de salida} 410 -275 0 0 0.25 0.25 {}
C {NOR2_COMPACT.sym} 0 0 0 0 {name=xDUT}
N -120 -20 -165 -20 {}
C {lab_pin.sym} -165 -20 0 0 {name=l_dut_A lab=A}
N -120 20 -165 20 {}
C {lab_pin.sym} -165 20 0 0 {name=l_dut_B lab=B}
N 120 0 165 0 {}
C {lab_pin.sym} 165 0 0 1 {name=l_dut_Z lab=Z}
N 0 -100 0 -120 {}
C {lab_pin.sym} 0 -120 0 1 {name=l_dut_vdd lab=VDD}
N 0 100 0 120 {}
C {gnd.sym} 0 120 0 0 {name=g_dut lab=0}
C {vsource.sym} -590 -160 0 0 {name=VVDD value=1.8 savecurrent=false}
N -590 -190 -590 -209 {}
C {lab_pin.sym} -590 -209 0 0 {name=l_src_VDD lab=VDD}
C {gnd.sym} -590 -130 0 0 {name=g_src_VDD lab=0}
C {fuente_estímulo.sym} -590 -36 0 0 {name=VA value="PWL(0 0.0 20n 0.0 20.1n 0.0 40n 0.0 40.1n 0.0 60n 0.0 60.1n 0.0 80n 0.0 80.1n 1.8 100n 1.8 100.1n 0.0 120n 0.0 120.1n 1.8 140n 1.8 140.1n 0.0 160n 0.0 160.1n 0.0 180n 0.0 180.1n 1.8 200n 1.8 200.1n 0.0 220n 0.0 220.1n 1.8 240n 1.8 240.1n 1.8 260n 1.8 260.1n 1.8 280n 1.8 280.1n 1.8 300n 1.8 300.1n 1.8 320n 1.8 320.1n 0.0)" etiqueta="PWL · A" savecurrent=false}
N -590 -66 -590 -85 {}
C {lab_pin.sym} -590 -85 0 0 {name=l_src_A lab=A}
C {gnd.sym} -590 -6 0 0 {name=g_src_A lab=0}
C {fuente_estímulo.sym} -590 88 0 0 {name=VB value="PWL(0 0.0 20n 0.0 20.1n 0.0 40n 0.0 40.1n 1.8 60n 1.8 60.1n 0.0 80n 0.0 80.1n 0.0 100n 0.0 100.1n 0.0 120n 0.0 120.1n 1.8 140n 1.8 140.1n 1.8 160n 1.8 160.1n 1.8 180n 1.8 180.1n 0.0 200n 0.0 200.1n 1.8 220n 1.8 220.1n 1.8 240n 1.8 240.1n 0.0 260n 0.0 260.1n 0.0 280n 0.0 280.1n 1.8 300n 1.8 300.1n 1.8 320n 1.8 320.1n 0.0)" etiqueta="PWL · B" savecurrent=false}
N -590 58 -590 39 {}
C {lab_pin.sym} -590 39 0 0 {name=l_src_B lab=B}
C {gnd.sym} -590 118 0 0 {name=g_src_B lab=0}
C {capa.sym} 440 -155 0 0 {name=C_Z value=10f m=1}
N 440 -185 440 -204 {}
C {lab_pin.sym} 440 -204 0 0 {name=l_load_Z lab=Z}
C {gnd.sym} 440 -125 0 0 {name=g_load_Z lab=0}
T {Modelo TT, temperatura y análisis transitorio} -640 292 0 0 0.25 0.25 {}
C {code.sym} -635 373 0 0 {name=SIM only_toplevel=true value=".lib /usr/local/share/pdk/sky130A/libs.tech/ngspice/sky130.lib.spice tt
.temp 27
.tran 0.02n 340n
.save v(A) v(B) v(Z) v(VDD) i(VVDD)
"}
T {.tran 0.02n 340n} -490 376 0 0 0.22 0.22 {}

T {Ondas de la simulación · Actividad 03} -500 674 0 0 0.5 0.5 {layer=4}
C {devices/launcher.sym} 125 690 0 0 {name=etapa27_load descr="LOAD WAVES" tclcommand="xschem raw_clear; xschem redraw"}
T {Transitorio · Entradas · Tiempo (s) / Tensión (V)} -500 733 0 0 0.31 0.31 {layer=4}
B 2 -500 760 160 1005 {flags=graph
y1=-0.15
y2=1.95
ypos1=0.17
ypos2=0.61
x1=0
x2=3.4e-07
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
rawfile=$netlist_dir/latest/TB_NOR2_COMPACT.raw
sim_type=tran
autoload=1}
T {Transitorio · Salidas · Tiempo (s) / Tensión (V)} 225 733 0 0 0.31 0.31 {layer=4}
B 2 225 760 885 1005 {flags=graph
y1=-0.15
y2=1.95
ypos1=-0.15
ypos2=1.95
x1=0
x2=3.4e-07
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
node="z"
rawfile=$netlist_dir/latest/TB_NOR2_COMPACT.raw
sim_type=tran
autoload=1}
