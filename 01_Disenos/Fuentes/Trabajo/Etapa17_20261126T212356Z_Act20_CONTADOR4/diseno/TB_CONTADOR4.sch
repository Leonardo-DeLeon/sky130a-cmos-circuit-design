v {xschem version=3.4.8RC file_version=1.3}
G {}
K {}
V {}
S {}
F {}
E {}
T {Banco nominal · Contador síncrono de 4 bits} 0 -145 0 0 0.48 0.48 {}
T {SKY130A TT · 1.8 V · 27 °C · 10 fF/salida · PWL 100 ps} 0 -80 0 0 0.28 0.28 {}
T {Dos vueltas, reset desde varios códigos y retención con reloj detenido.} 0 -50 0 0 0.28 0.28 {}
C {CONTADOR4.sym} 580 230 0 0 {name=xDUT}
N 410 200 460 200 {lab=CLK}
C {lab_pin.sym} 410 200 0 0 {name=l1 lab=CLK}
N 410 260 460 260 {lab=RST}
C {lab_pin.sym} 410 260 0 0 {name=l2 lab=RST}
N 700 170 750 170 {lab=Q0}
C {lab_pin.sym} 750 170 0 1 {name=l3 lab=Q0}
N 700 210 750 210 {lab=Q1}
C {lab_pin.sym} 750 210 0 1 {name=l4 lab=Q1}
N 700 250 750 250 {lab=Q2}
C {lab_pin.sym} 750 250 0 1 {name=l5 lab=Q2}
N 700 290 750 290 {lab=Q3}
C {lab_pin.sym} 750 290 0 1 {name=l6 lab=Q3}
N 580 80 580 120 {lab=VDD}
C {lab_pin.sym} 580 80 0 0 {name=l7 lab=VDD}
N 580 340 580 380 {lab=0}
C {lab_pin.sym} 580 380 0 0 {name=l8 lab=0}
C {vsource.sym} 135 45 0 0 {name=VCLK value="PWL(0 0.0 23.95n 0.0 24.05n 1.8 36.95n 1.8 37.05n 0.0 49.95n 0.0 50.05n 1.8 62.95n 1.8 63.05n 0.0 75.95n 0.0 76.05n 1.8 88.95n 1.8 89.05n 0.0 101.95n 0.0 102.05n 1.8 114.95n 1.8 115.05n 0.0 127.95n 0.0 128.05n 1.8 140.95n 1.8 141.05n 0.0 153.95n 0.0 154.05n 1.8 166.95n 1.8 167.05n 0.0 179.95n 0.0 180.05n 1.8 192.95n 1.8 193.05n 0.0 205.95n 0.0 206.05n 1.8 218.95n 1.8 219.05n 0.0 231.95n 0.0 232.05n 1.8 244.95n 1.8 245.05n 0.0 257.95n 0.0 258.05n 1.8 270.95n 1.8 271.05n 0.0 283.95n 0.0 284.05n 1.8 296.95n 1.8 297.05n 0.0 309.95n 0.0 310.05n 1.8 322.95n 1.8 323.05n 0.0 335.95n 0.0 336.05n 1.8 348.95n 1.8 349.05n 0.0 361.95n 0.0 362.05n 1.8 374.95n 1.8 375.05n 0.0 387.95n 0.0 388.05n 1.8 400.95n 1.8 401.05n 0.0 413.95n 0.0 414.05n 1.8 426.95n 1.8 427.05n 0.0 439.95n 0.0 440.05n 1.8 452.95n 1.8 453.05n 0.0 465.95n 0.0 466.05n 1.8 478.95n 1.8 479.05n 0.0 491.95n 0.0 492.05n 1.8 504.95n 1.8 505.05n 0.0 517.95n 0.0 518.05n 1.8 530.95n 1.8 531.05n 0.0 543.95n 0.0 544.05n 1.8 556.95n 1.8 557.05n 0.0 569.95n 0.0 570.05n 1.8 582.95n 1.8 583.05n 0.0 595.95n 0.0 596.05n 1.8 608.95n 1.8 609.05n 0.0 621.95n 0.0 622.05n 1.8 634.95n 1.8 635.05n 0.0 647.95n 0.0 648.05n 1.8 660.95n 1.8 661.05n 0.0 673.95n 0.0 674.05n 1.8 686.95n 1.8 687.05n 0.0 699.95n 0.0 700.05n 1.8 712.95n 1.8 713.05n 0.0 725.95n 0.0 726.05n 1.8 738.95n 1.8 739.05n 0.0 751.95n 0.0 752.05n 1.8 764.95n 1.8 765.05n 0.0 777.95n 0.0 778.05n 1.8 790.95n 1.8 791.05n 0.0 803.95n 0.0 804.05n 1.8 816.95n 1.8 817.05n 0.0 829.95n 0.0 830.05n 1.8 842.95n 1.8 843.05n 0.0 855.95n 0.0 856.05n 1.8 868.95n 1.8 869.05n 0.0 881.95n 0.0 882.05n 1.8 894.95n 1.8 895.05n 0.0 907.95n 0.0 908.05n 1.8 920.95n 1.8 921.05n 0.0 933.95n 0.0 934.05n 1.8 946.95n 1.8 947.05n 0.0 959.95n 0.0 960.05n 1.8 972.95n 1.8 973.05n 0.0 985.95n 0.0 986.05n 1.8 998.95n 1.8 999.05n 0.0 1011.95n 0.0 1012.05n 1.8 1024.95n 1.8 1025.05n 0.0 1037.95n 0.0 1038.05n 1.8 1050.95n 1.8 1051.05n 0.0 1063.95n 0.0 1064.05n 1.8 1076.95n 1.8 1077.05n 0.0 1089.95n 0.0 1090.05n 1.8 1102.95n 1.8 1103.05n 0.0 1115.95n 0.0 1116.05n 1.8 1128.95n 1.8 1129.05n 0.0 1141.95n 0.0 1142.05n 1.8 1154.95n 1.8 1155.05n 0.0 1167.95n 0.0 1168.05n 1.8 1220.95n 1.8 1221.05n 0.0 1246.95n 0.0 1247.05n 1.8 1259.95n 1.8 1260.05n 0.0 1327.95n 0.0 1328.05n 1.8 1340.95n 1.8 1341.05n 0.0)" hide_texts=true}
C {lab_pin.sym} 135 15 0 0 {name=l9 lab=CLK}
C {gnd.sym} 135 75 0 0 {name=gs0 lab=0}
C {vsource.sym} 135 165 0 0 {name=VRST value="PWL(0 1.8 67.95n 1.8 68.05n 0.0 924.95n 0.0 925.05n 1.8 950.95n 1.8 951.05n 0.0 1184.95n 0.0 1185.05n 1.8 1319.95n 1.8 1320.05n 0.0)" hide_texts=true}
C {lab_pin.sym} 135 135 0 0 {name=l10 lab=RST}
C {gnd.sym} 135 195 0 0 {name=gs1 lab=0}
C {vsource.sym} 135 285 0 0 {name=VVDD value="1.8" hide_texts=true}
C {lab_pin.sym} 135 255 0 0 {name=l11 lab=VDD}
C {gnd.sym} 135 315 0 0 {name=gs2 lab=0}
C {capa.sym} 900 230 0 0 {name=CQ0 value=10f m=1}
C {lab_pin.sym} 900 200 0 0 {name=l12 lab=Q0}
C {gnd.sym} 900 260 0 0 {name=gc0 lab=0}
C {capa.sym} 1055 230 0 0 {name=CQ1 value=10f m=1}
C {lab_pin.sym} 1055 200 0 0 {name=l13 lab=Q1}
C {gnd.sym} 1055 260 0 0 {name=gc1 lab=0}
C {capa.sym} 1210 230 0 0 {name=CQ2 value=10f m=1}
C {lab_pin.sym} 1210 200 0 0 {name=l14 lab=Q2}
C {gnd.sym} 1210 260 0 0 {name=gc2 lab=0}
C {capa.sym} 1365 230 0 0 {name=CQ3 value=10f m=1}
C {lab_pin.sym} 1365 200 0 0 {name=l15 lab=Q3}
C {gnd.sym} 1365 260 0 0 {name=gc3 lab=0}
C {code_shown.sym} 0 460 0 0 {name=SIM only_toplevel=true value=".lib /usr/local/share/pdk/sky130A/libs.tech/ngspice/sky130.lib.spice tt
.temp 27
.options klu reltol=1e-5 abstol=1e-13 vntol=1e-7
.save v(clk) v(rst) v(q0) v(q1) v(q2) v(q3)
.tran 50p 1357.0n 0 50p"}

T {Ondas de la simulación · Actividad 20} 0 754 0 0 0.5 0.5 {layer=4}
C {devices/launcher.sym} 625 770 0 0 {name=etapa27_load descr="LOAD WAVES" tclcommand="xschem raw_clear; xschem redraw"}
T {Transitorio · Entradas · Tiempo (s) / Tensión (V)} 0 813 0 0 0.31 0.31 {layer=4}
B 2 0 840 660 1085 {flags=graph
y1=-0.15
y2=1.95
ypos1=0.17
ypos2=0.61
x1=0
x2=1.357e-06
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
node="clk
rst"
rawfile=$netlist_dir/latest/TB_CONTADOR4.raw
sim_type=tran
autoload=1}
T {Transitorio · Salidas · Tiempo (s) / Tensión (V)} 725 813 0 0 0.31 0.31 {layer=4}
B 2 725 840 1385 1085 {flags=graph
y1=-0.15
y2=1.95
ypos1=0.17
ypos2=1.03
x1=0
x2=1.357e-06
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
color="6 15 4 8"
node="q0
q1
q2
q3"
rawfile=$netlist_dir/latest/TB_CONTADOR4.raw
sim_type=tran
autoload=1}
