v {xschem version=3.4.8RC file_version=1.3}
G {}
K {}
V {}
S {}
F {}
E {}
T {Actividad 8  |  NAND4} -640 -380 0 0 0.55 0.55 {}
T {Y = 0 solo para 1111  |  TT, 1.8 V, 27 °C, 10 fF por salida} -640 -333 0 0 0.28 0.28 {}
T {Estímulos editables en cada fuente} -640 -275 0 0 0.25 0.25 {}
T {DUT definitivo} -40 -275 0 0 0.25 0.25 {}
T {Cargas de salida} 410 -275 0 0 0.25 0.25 {}
C {NAND4.sym} 0 0 0 0 {name=xDUT}
N -60 -150 -60 -170 {}
C {lab_pin.sym} -60 -170 0 1 {name=l_dut_vdd lab=VDD}
N 160 0 205 0 {}
C {lab_pin.sym} 205 0 0 1 {name=l_dut_Y lab=Y}
N -180 -60 -225 -60 {}
C {lab_pin.sym} -225 -60 0 0 {name=l_dut_A lab=A}
N -180 -20 -225 -20 {}
C {lab_pin.sym} -225 -20 0 0 {name=l_dut_B lab=B}
N -180 20 -225 20 {}
C {lab_pin.sym} -225 20 0 0 {name=l_dut_C lab=C}
N -180 60 -225 60 {}
C {lab_pin.sym} -225 60 0 0 {name=l_dut_D lab=D}
N -60 150 -60 170 {}
C {gnd.sym} -60 170 0 0 {name=g_dut lab=0}
C {vsource.sym} -590 -160 0 0 {name=VVDD value=1.8 savecurrent=false}
N -590 -190 -590 -209 {}
C {lab_pin.sym} -590 -209 0 0 {name=l_src_VDD lab=VDD}
C {gnd.sym} -590 -130 0 0 {name=g_src_VDD lab=0}
C {fuente_estímulo.sym} -590 -36 0 0 {name=VA value="DC 0 PWL(0 0 160n 0.0 160.1n 1.8 340n 1.8 340.1n 0.0 360n 0.0 360.1n 1.8 500n 1.8)" etiqueta="PWL · A" savecurrent=false}
N -590 -66 -590 -85 {}
C {lab_pin.sym} -590 -85 0 0 {name=l_src_A lab=A}
C {gnd.sym} -590 -6 0 0 {name=g_src_A lab=0}
C {fuente_estímulo.sym} -590 88 0 0 {name=VB value="DC 0 PWL(0 0 80n 0.0 80.1n 1.8 240n 1.8 240.1n 0.0 320n 0.0 320.1n 1.8 380n 1.8 380.1n 0.0 400n 0.0 400.1n 1.8 500n 1.8)" etiqueta="PWL · B" savecurrent=false}
N -590 58 -590 39 {}
C {lab_pin.sym} -590 39 0 0 {name=l_src_B lab=B}
C {gnd.sym} -590 118 0 0 {name=g_src_B lab=0}
C {fuente_estímulo.sym} -590 212 0 0 {name=VC value="DC 0 PWL(0 0 40n 0.0 40.1n 1.8 120n 1.8 120.1n 0.0 200n 0.0 200.1n 1.8 280n 1.8 280.1n 0.0 320n 0.0 320.1n 1.8 420n 1.8 420.1n 0.0 440n 0.0 440.1n 1.8 500n 1.8)" etiqueta="PWL · C" savecurrent=false}
N -590 182 -590 163 {}
C {lab_pin.sym} -590 163 0 0 {name=l_src_C lab=C}
C {gnd.sym} -590 242 0 0 {name=g_src_C lab=0}
C {fuente_estímulo.sym} -405 -160 0 0 {name=VD value="DC 0 PWL(0 0 20n 0.0 20.1n 1.8 60n 1.8 60.1n 0.0 100n 0.0 100.1n 1.8 140n 1.8 140.1n 0.0 180n 0.0 180.1n 1.8 220n 1.8 220.1n 0.0 260n 0.0 260.1n 1.8 300n 1.8 300.1n 0.0 320n 0.0 320.1n 1.8 460n 1.8 460.1n 0.0 480n 0.0 480.1n 1.8 500n 1.8)" etiqueta="PWL · D" savecurrent=false}
N -405 -190 -405 -209 {}
C {lab_pin.sym} -405 -209 0 0 {name=l_src_D lab=D}
C {gnd.sym} -405 -130 0 0 {name=g_src_D lab=0}
C {capa.sym} 440 -155 0 0 {name=C_Y value=10f m=1}
N 440 -185 440 -204 {}
C {lab_pin.sym} 440 -204 0 0 {name=l_load_Y lab=Y}
C {gnd.sym} 440 -125 0 0 {name=g_load_Y lab=0}
T {Modelo TT, temperatura y análisis transitorio} -640 292 0 0 0.25 0.25 {}
C {code.sym} -635 373 0 0 {name=SIM only_toplevel=true value=".lib /usr/local/share/pdk/sky130A/libs.tech/ngspice/sky130.lib.spice tt
.temp 27
.tran 10p 500n
.save v(A) v(B) v(C) v(D) v(Y) v(VDD) i(VVDD)
"}
T {.tran 10p 500n} -490 376 0 0 0.22 0.22 {}

T {Ondas de la simulación · Actividad 08} -500 674 0 0 0.5 0.5 {layer=4}
C {devices/launcher.sym} 125 690 0 0 {name=etapa27_load descr="LOAD WAVES" tclcommand="xschem raw_clear; xschem redraw"}
T {Transitorio · Entradas · Tiempo (s) / Tensión (V)} -500 733 0 0 0.31 0.31 {layer=4}
B 2 -500 760 160 1005 {flags=graph
y1=-0.15
y2=1.95
ypos1=0.17
ypos2=1.03
x1=0
x2=5e-07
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
color="4 6 15 8"
node="a
b
c
d"
rawfile=$netlist_dir/latest/TB_NAND4.raw
sim_type=tran
autoload=1}
T {Transitorio · Salidas · Tiempo (s) / Tensión (V)} 225 733 0 0 0.31 0.31 {layer=4}
B 2 225 760 885 1005 {flags=graph
y1=-0.15
y2=1.95
ypos1=-0.15
ypos2=1.95
x1=0
x2=5e-07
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
rawfile=$netlist_dir/latest/TB_NAND4.raw
sim_type=tran
autoload=1}
