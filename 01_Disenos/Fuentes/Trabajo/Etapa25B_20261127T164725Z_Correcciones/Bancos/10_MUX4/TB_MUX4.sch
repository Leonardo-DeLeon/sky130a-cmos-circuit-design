v {xschem version=3.4.8RC file_version=1.3}
G {}
K {}
V {}
S {}
F {}
E {}
T {Actividad 10  |  MUX4} -640 -380 0 0 0.55 0.55 {}
T {Y = D[2*S1 + S0]  |  TT, 1.8 V, 27 °C, 10 fF por salida} -640 -333 0 0 0.28 0.28 {}
T {Estímulos editables en cada fuente} -640 -275 0 0 0.25 0.25 {}
T {DUT definitivo} -40 -275 0 0 0.25 0.25 {}
T {Cargas de salida} 410 -275 0 0 0.25 0.25 {}
C {MUX4.sym} 0 0 0 0 {name=xDUT}
N -120 0 -165 0 {}
C {lab_pin.sym} -165 0 0 0 {name=l_dut_D0 lab=D0}
N -120 40 -165 40 {}
C {lab_pin.sym} -165 40 0 0 {name=l_dut_D1 lab=D1}
N -120 80 -165 80 {}
C {lab_pin.sym} -165 80 0 0 {name=l_dut_D2 lab=D2}
N -120 120 -165 120 {}
C {lab_pin.sym} -165 120 0 0 {name=l_dut_D3 lab=D3}
N -120 160 -165 160 {}
C {lab_pin.sym} -165 160 0 0 {name=l_dut_S0 lab=S0}
N -120 200 -165 200 {}
C {lab_pin.sym} -165 200 0 0 {name=l_dut_S1 lab=S1}
N 110 100 155 100 {}
C {lab_pin.sym} 155 100 0 1 {name=l_dut_Y lab=Y}
N 0 -50 0 -70 {}
C {lab_pin.sym} 0 -70 0 1 {name=l_dut_vdd lab=VDD}
N 0 250 0 270 {}
C {gnd.sym} 0 270 0 0 {name=g_dut lab=0}
C {vsource.sym} -590 -160 0 0 {name=Vsupply value=1.8 savecurrent=false}
N -590 -190 -590 -209 {}
C {lab_pin.sym} -590 -209 0 0 {name=l_src_VDD lab=VDD}
C {gnd.sym} -590 -130 0 0 {name=g_src_VDD lab=0}
C {fuente_estímulo.sym} -590 -36 0 0 {name=VD0 value="PWL(0 0 12n 0 12.15n 1.8 36n 1.8 36.15n 0 60n 0 60.15n 1.8 84n 1.8 84.15n 0 108n 0 108.15n 1.8 132n 1.8 132.15n 0 156n 0 156.15n 1.8 180n 1.8 180.15n 0 204n 0 204.15n 1.8 228n 1.8 228.15n 0 252n 0 252.15n 1.8 276n 1.8 276.15n 0 300n 0 300.15n 1.8 324n 1.8 324.15n 0 348n 0 348.15n 1.8 372n 1.8 372.15n 0 396n 0 396.15n 1.8 420n 1.8 420.15n 0 444n 0 444.15n 1.8 468n 1.8 468.15n 0 492n 0 492.15n 1.8 516n 1.8 516.15n 0 540n 0 540.15n 1.8 564n 1.8 564.15n 0 588n 0 588.15n 1.8 612n 1.8 612.15n 0 636n 0 636.15n 1.8 660n 1.8 660.15n 0 684n 0 684.15n 1.8 708n 1.8 708.15n 0 732n 0 732.15n 1.8 756n 1.8 756.15n 0 780n 0 780.15n 1.8 792n 1.8 792.15n 0 )" etiqueta="PWL · D0" savecurrent=false}
N -590 -66 -590 -85 {}
C {lab_pin.sym} -590 -85 0 0 {name=l_src_D0 lab=D0}
C {gnd.sym} -590 -6 0 0 {name=g_src_D0 lab=0}
C {fuente_estímulo.sym} -590 88 0 0 {name=VD1 value="PWL(0 0 24n 0 24.15n 1.8 72n 1.8 72.15n 0 120n 0 120.15n 1.8 168n 1.8 168.15n 0 216n 0 216.15n 1.8 264n 1.8 264.15n 0 312n 0 312.15n 1.8 360n 1.8 360.15n 0 408n 0 408.15n 1.8 456n 1.8 456.15n 0 504n 0 504.15n 1.8 552n 1.8 552.15n 0 600n 0 600.15n 1.8 648n 1.8 648.15n 0 696n 0 696.15n 1.8 744n 1.8 744.15n 0 816n 0 816.15n 1.8 828n 1.8 828.15n 0 912n 0 912.15n 1.8 )" etiqueta="PWL · D1" savecurrent=false}
N -590 58 -590 39 {}
C {lab_pin.sym} -590 39 0 0 {name=l_src_D1 lab=D1}
C {gnd.sym} -590 118 0 0 {name=g_src_D1 lab=0}
C {fuente_estímulo.sym} -590 212 0 0 {name=VD2 value="PWL(0 0 48n 0 48.15n 1.8 144n 1.8 144.15n 0 240n 0 240.15n 1.8 336n 1.8 336.15n 0 432n 0 432.15n 1.8 528n 1.8 528.15n 0 624n 0 624.15n 1.8 720n 1.8 720.15n 0 852n 0 852.15n 1.8 864n 1.8 864.15n 0 912n 0 912.15n 1.8 )" etiqueta="PWL · D2" savecurrent=false}
N -590 182 -590 163 {}
C {lab_pin.sym} -590 163 0 0 {name=l_src_D2 lab=D2}
C {gnd.sym} -590 242 0 0 {name=g_src_D2 lab=0}
C {fuente_estímulo.sym} -405 -160 0 0 {name=VD3 value="PWL(0 0 96n 0 96.15n 1.8 288n 1.8 288.15n 0 480n 0 480.15n 1.8 672n 1.8 672.15n 0 888n 0 888.15n 1.8 900n 1.8 900.15n 0 )" etiqueta="PWL · D3" savecurrent=false}
N -405 -190 -405 -209 {}
C {lab_pin.sym} -405 -209 0 0 {name=l_src_D3 lab=D3}
C {gnd.sym} -405 -130 0 0 {name=g_src_D3 lab=0}
C {fuente_estímulo.sym} -405 -36 0 0 {name=VS0 value="PWL(0 0 192n 0 192.15n 1.8 576n 1.8 576.15n 0 804n 0 804.15n 1.8 840n 1.8 840.15n 0 876n 0 876.15n 1.8 912n 1.8 912.15n 0 924n 0 924.15n 1.8 948n 1.8 948.15n 0 )" etiqueta="PWL · S0" savecurrent=false}
N -405 -66 -405 -85 {}
C {lab_pin.sym} -405 -85 0 0 {name=l_src_S0 lab=S0}
C {gnd.sym} -405 -6 0 0 {name=g_src_S0 lab=0}
C {fuente_estímulo.sym} -405 88 0 0 {name=VS1 value="PWL(0 0 384n 0 384.15n 1.8 768n 1.8 768.15n 0 840n 0 840.15n 1.8 912n 1.8 912.15n 0 936n 0 936.15n 1.8 960n 1.8 960.15n 0 )" etiqueta="PWL · S1" savecurrent=false}
N -405 58 -405 39 {}
C {lab_pin.sym} -405 39 0 0 {name=l_src_S1 lab=S1}
C {gnd.sym} -405 118 0 0 {name=g_src_S1 lab=0}
C {capa.sym} 440 -155 0 0 {name=C_Y value=10f m=1}
N 440 -185 440 -204 {}
C {lab_pin.sym} 440 -204 0 0 {name=l_load_Y lab=Y}
C {gnd.sym} 440 -125 0 0 {name=g_load_Y lab=0}
T {Modelo TT, temperatura y análisis transitorio} -640 292 0 0 0.25 0.25 {}
C {code.sym} -635 373 0 0 {name=SIM only_toplevel=true value=".lib /usr/local/share/pdk/sky130A/libs.tech/ngspice/sky130.lib.spice tt
.temp 27
.tran 20p 972n 0 20p
.save v(D0) v(D1) v(D2) v(D3) v(S0) v(S1) v(Y) v(VDD) i(Vsupply)
"}
T {.tran 20p 972n 0 20p} -490 376 0 0 0.22 0.22 {}

T {Ondas de la simulación · Actividad 10} -500 674 0 0 0.5 0.5 {layer=4}
C {devices/launcher.sym} 125 690 0 0 {name=etapa27_load descr="LOAD WAVES" tclcommand="xschem raw_clear; xschem redraw"}
T {Transitorio · Datos de entrada · Tiempo (s) / Tensión (V)} -500 733 0 0 0.31 0.31 {layer=4}
B 2 -500 760 160 1005 {flags=graph
y1=-0.15
y2=1.95
ypos1=0.17
ypos2=1.03
x1=0
x2=9.72e-07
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
node="d0
d1
d2
d3"
rawfile=$netlist_dir/latest/TB_MUX4.raw
sim_type=tran
autoload=1}
T {Transitorio · Selección · Tiempo (s) / Tensión (V)} 225 733 0 0 0.31 0.31 {layer=4}
B 2 225 760 885 1005 {flags=graph
y1=-0.15
y2=1.95
ypos1=0.17
ypos2=0.61
x1=0
x2=9.72e-07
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
color="6 15"
node="s0
s1"
rawfile=$netlist_dir/latest/TB_MUX4.raw
sim_type=tran
autoload=1}
T {Transitorio · Salida · Tiempo (s) / Tensión (V)} -500 1033 0 0 0.31 0.31 {layer=4}
B 2 -500 1060 160 1305 {flags=graph
y1=-0.15
y2=1.95
ypos1=-0.15
ypos2=1.95
x1=0
x2=9.72e-07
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
node="y"
rawfile=$netlist_dir/latest/TB_MUX4.raw
sim_type=tran
autoload=1}
