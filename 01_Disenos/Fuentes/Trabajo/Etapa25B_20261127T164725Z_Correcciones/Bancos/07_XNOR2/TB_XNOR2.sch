v {xschem version=3.4.8RC file_version=1.3}
G {}
K {}
V {}
S {}
F {}
E {}
T {Actividad 7  |  XNOR2} -640 -380 0 0 0.55 0.55 {}
T {Y = 1 si A = B  |  TT, 1.8 V, 27 °C, 10 fF por salida} -640 -333 0 0 0.28 0.28 {}
T {Estímulos editables en cada fuente} -640 -275 0 0 0.25 0.25 {}
T {DUT definitivo} -40 -275 0 0 0.25 0.25 {}
T {Cargas de salida} 410 -275 0 0 0.25 0.25 {}
C {XNOR2.sym} 0 0 0 0 {name=xDUT}
N -50 -30 -95 -30 {}
C {lab_pin.sym} -95 -30 0 0 {name=l_dut_A lab=A}
N -50 30 -95 30 {}
C {lab_pin.sym} -95 30 0 0 {name=l_dut_B lab=B}
N 50 -100 50 -120 {}
C {lab_pin.sym} 50 -120 0 1 {name=l_dut_vdd lab=VDD}
N 50 100 50 120 {}
C {gnd.sym} 50 120 0 0 {name=g_dut lab=0}
N 240 0 285 0 {}
C {lab_pin.sym} 285 0 0 1 {name=l_dut_Y lab=Y}
C {vsource.sym} -590 -160 0 0 {name=VVDD value=1.8 savecurrent=false}
N -590 -190 -590 -209 {}
C {lab_pin.sym} -590 -209 0 0 {name=l_src_VDD lab=VDD}
C {gnd.sym} -590 -130 0 0 {name=g_src_VDD lab=0}
C {fuente_estímulo.sym} -590 -36 0 0 {name=VA value="DC 0 PWL(0 0 40n 0.0 40.1n 1.8 80n 1.8 80.1n 0.0 100n 0.0 100.1n 1.8 120n 1.8 120.1n 0.0 160n 0.0 160.1n 1.8 180n 1.8 180.1n 0.0 220n 0.0)" etiqueta="PWL · A" savecurrent=false}
N -590 -66 -590 -85 {}
C {lab_pin.sym} -590 -85 0 0 {name=l_src_A lab=A}
C {gnd.sym} -590 -6 0 0 {name=g_src_A lab=0}
C {fuente_estímulo.sym} -590 88 0 0 {name=VB value="DC 0 PWL(0 0 20n 0.0 20.1n 1.8 60n 1.8 60.1n 0.0 100n 0.0 100.1n 1.8 120n 1.8 120.1n 0.0 140n 0.0 140.1n 1.8 160n 1.8 160.1n 0.0 180n 0.0 180.1n 1.8 200n 1.8 200.1n 0.0 220n 0.0)" etiqueta="PWL · B" savecurrent=false}
N -590 58 -590 39 {}
C {lab_pin.sym} -590 39 0 0 {name=l_src_B lab=B}
C {gnd.sym} -590 118 0 0 {name=g_src_B lab=0}
C {capa.sym} 440 -155 0 0 {name=C_Y value=10f m=1}
N 440 -185 440 -204 {}
C {lab_pin.sym} 440 -204 0 0 {name=l_load_Y lab=Y}
C {gnd.sym} 440 -125 0 0 {name=g_load_Y lab=0}
T {Modelo TT, temperatura y análisis transitorio} -640 292 0 0 0.25 0.25 {}
C {code.sym} -635 373 0 0 {name=SIM only_toplevel=true value=".lib /usr/local/share/pdk/sky130A/libs.tech/ngspice/sky130.lib.spice tt
.temp 27
.tran 5p 220n
.save v(A) v(B) v(Y) v(VDD) i(VVDD)
"}
T {.tran 5p 220n} -490 376 0 0 0.22 0.22 {}

T {Ondas de la simulación · Actividad 07} -500 674 0 0 0.5 0.5 {layer=4}
C {devices/launcher.sym} 125 690 0 0 {name=etapa27_load descr="LOAD WAVES" tclcommand="xschem raw_clear; xschem redraw"}
T {Transitorio · Entradas · Tiempo (s) / Tensión (V)} -500 733 0 0 0.31 0.31 {layer=4}
B 2 -500 760 160 1005 {flags=graph
y1=-0.15
y2=1.95
ypos1=0.17
ypos2=0.61
x1=0
x2=2.2e-07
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
rawfile=$netlist_dir/latest/TB_XNOR2.raw
sim_type=tran
autoload=1}
T {Transitorio · Salidas · Tiempo (s) / Tensión (V)} 225 733 0 0 0.31 0.31 {layer=4}
B 2 225 760 885 1005 {flags=graph
y1=-0.15
y2=1.95
ypos1=-0.15
ypos2=1.95
x1=0
x2=2.2e-07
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
rawfile=$netlist_dir/latest/TB_XNOR2.raw
sim_type=tran
autoload=1}
