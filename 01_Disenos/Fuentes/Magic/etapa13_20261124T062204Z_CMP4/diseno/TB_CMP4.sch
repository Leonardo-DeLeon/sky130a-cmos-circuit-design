v {xschem version=3.4.8RC file_version=1.3}
G {}
K {}
V {}
S {}
F {}
E {}
T {Banco transitorio del CMP4} 0 -200 0 0 0.52 0.52 {}
T {TT, 1.8 V, 27 °C, 10 fF por salida externa. 10 transiciones del lote 00.} 0 -140 0 0 0.30 0.30 {}
C {CMP4.sym} 670 410 0 0 {name=xDUT}
N 430 270 480 270 {lab=A3}
C {lab_pin.sym} 430 270 0 0 {name=l1 lab=A3}
N 430 310 480 310 {lab=A2}
C {lab_pin.sym} 430 310 0 0 {name=l2 lab=A2}
N 430 350 480 350 {lab=A1}
C {lab_pin.sym} 430 350 0 0 {name=l3 lab=A1}
N 430 390 480 390 {lab=A0}
C {lab_pin.sym} 430 390 0 0 {name=l4 lab=A0}
N 430 430 480 430 {lab=B3}
C {lab_pin.sym} 430 430 0 0 {name=l5 lab=B3}
N 430 470 480 470 {lab=B2}
C {lab_pin.sym} 430 470 0 0 {name=l6 lab=B2}
N 430 510 480 510 {lab=B1}
C {lab_pin.sym} 430 510 0 0 {name=l7 lab=B1}
N 430 550 480 550 {lab=B0}
C {lab_pin.sym} 430 550 0 0 {name=l8 lab=B0}
N 860 340 910 340 {lab=GT}
C {lab_pin.sym} 910 340 0 1 {name=l9 lab=GT}
N 860 410 910 410 {lab=EQ}
C {lab_pin.sym} 910 410 0 1 {name=l10 lab=EQ}
N 860 480 910 480 {lab=LT}
C {lab_pin.sym} 910 480 0 1 {name=l11 lab=LT}
N 670 161 670 193 {lab=VDD}
C {lab_pin.sym} 670 161 0 0 {name=l12 lab=VDD}
N 670 627 670 659 {lab=0}
C {lab_pin.sym} 670 659 0 0 {name=l13 lab=0}
C {vsource.sym} 75 135 0 0 {name=VA3 value="PWL(0p 0 32000p 0 32100p 1.8 64000p 1.8 64100p 0 96000p 0 96100p 1.8 128000p 1.8 128100p 0 160000p 0
+ 160100p 1.8 192000p 1.8 192100p 0 256000p 0 256100p 1.8 384000p 1.8 384100p 0 448000p 0 448100p 1.8 512000p 1.8
+ 512100p 0)" hide_texts=true}
N 33 105 75 105 {lab=A3}
C {lab_pin.sym} 33 105 0 0 {name=l14 lab=A3}
C {gnd.sym} 75 165 0 0 {name=g0 lab=0}
C {vsource.sym} 75 255 0 0 {name=VA2 value="PWL(0p 0 192000p 0 192100p 1.8 256000p 1.8 256100p 0 384000p 0 384100p 1.8 512000p 1.8 512100p 0)" hide_texts=true}
N 33 225 75 225 {lab=A2}
C {lab_pin.sym} 33 225 0 0 {name=l15 lab=A2}
C {gnd.sym} 75 285 0 0 {name=g1 lab=0}
C {vsource.sym} 75 375 0 0 {name=VA1 value="PWL(0p 0 128000p 0 128100p 1.8 192000p 1.8 192100p 0 224000p 0 224100p 1.8 256000p 1.8 256100p 0 288000p 0
+ 288100p 1.8 320000p 1.8 320100p 0 352000p 0 352100p 1.8 384000p 1.8 384100p 0 416000p 0 416100p 1.8 448000p 1.8
+ 448100p 0)" hide_texts=true}
N 33 345 75 345 {lab=A1}
C {lab_pin.sym} 33 345 0 0 {name=l16 lab=A1}
C {gnd.sym} 75 405 0 0 {name=g2 lab=0}
C {vsource.sym} 75 495 0 0 {name=VA0 value="PWL(0p 0 128000p 0 128100p 1.8 192000p 1.8 192100p 0)" hide_texts=true}
N 33 465 75 465 {lab=A0}
C {lab_pin.sym} 33 465 0 0 {name=l17 lab=A0}
C {gnd.sym} 75 525 0 0 {name=g3 lab=0}
C {vsource.sym} 75 615 0 0 {name=VB3 value="PWL(0p 1.8 192000p 1.8 192100p 0 256000p 0 256100p 1.8 320000p 1.8 320100p 0 384000p 0 384100p 1.8 448000p 1.8
+ 448100p 0 480000p 0 480100p 1.8 512000p 1.8 512100p 0)" hide_texts=true}
N 33 585 75 585 {lab=B3}
C {lab_pin.sym} 33 585 0 0 {name=l18 lab=B3}
C {gnd.sym} 75 645 0 0 {name=g4 lab=0}
C {vsource.sym} 280 135 0 0 {name=VB2 value="PWL(0p 1.8 256000p 1.8 256100p 0 320000p 0 320100p 1.8 384000p 1.8 384100p 0)" hide_texts=true}
N 238 105 280 105 {lab=B2}
C {lab_pin.sym} 238 105 0 0 {name=l19 lab=B2}
C {gnd.sym} 280 165 0 0 {name=g5 lab=0}
C {vsource.sym} 280 255 0 0 {name=VB1 value="PWL(0p 0 64000p 0 64100p 1.8 128000p 1.8 128100p 0 192000p 0 192100p 1.8 448000p 1.8 448100p 0)" hide_texts=true}
N 238 225 280 225 {lab=B1}
C {lab_pin.sym} 238 225 0 0 {name=l20 lab=B1}
C {gnd.sym} 280 285 0 0 {name=g6 lab=0}
C {vsource.sym} 280 375 0 0 {name=VB0 value="PWL(0p 0 64000p 0 64100p 1.8 128000p 1.8 128100p 0 192000p 0 192100p 1.8 448000p 1.8 448100p 0 544000p 0
+ 544100p 1.8 608000p 1.8 608100p 0)" hide_texts=true}
N 238 345 280 345 {lab=B0}
C {lab_pin.sym} 238 345 0 0 {name=l21 lab=B0}
C {gnd.sym} 280 405 0 0 {name=g7 lab=0}
C {vsource.sym} 280 495 0 0 {name=VVDD value="1.8" hide_texts=true}
N 238 465 280 465 {lab=VDD}
C {lab_pin.sym} 238 465 0 0 {name=l22 lab=VDD}
C {gnd.sym} 280 525 0 0 {name=g8 lab=0}
C {capa.sym} 890 250 0 0 {name=CLGT m=1 value=10f}
N 848 220 890 220 {lab=GT}
C {lab_pin.sym} 848 220 0 0 {name=l23 lab=GT}
C {gnd.sym} 890 280 0 0 {name=gc0 lab=0}
C {capa.sym} 1040 250 0 0 {name=CLEQ m=1 value=10f}
N 998 220 1040 220 {lab=EQ}
C {lab_pin.sym} 998 220 0 0 {name=l24 lab=EQ}
C {gnd.sym} 1040 280 0 0 {name=gc1 lab=0}
C {capa.sym} 1190 250 0 0 {name=CLLT m=1 value=10f}
N 1148 220 1190 220 {lab=LT}
C {lab_pin.sym} 1148 220 0 0 {name=l25 lab=LT}
C {gnd.sym} 1190 280 0 0 {name=gc2 lab=0}
C {code.sym} 950 405 0 0 {name=SIM only_toplevel=true value=".lib /usr/local/share/pdk/sky130A/libs.tech/ngspice/sky130.lib.spice tt
.temp 27
.control
set wr_singlescale
set numdgt=12
set wr_vecnames
tran 10p 640000p 0 10p
wrdata TB_CMP4_tran.tsv v(A3) v(A2) v(A1) v(A0) v(B3) v(B2) v(B1) v(B0) v(GT) v(EQ) v(LT) v(xdut.gt_h) v(xdut.eq_h) v(xdut.lt_h) v(xdut.gt_l) v(xdut.eq_l) v(xdut.lt_l)
write TB_CMP4.raw V(A3) V(A2) V(A1) V(A0) V(B3) V(B2) V(B1) V(B0) V(GT) V(EQ) V(LT)
quit
.endc"}

T {Ondas de la simulación · Actividad 16} 0 954 0 0 0.5 0.5 {layer=4}
C {devices/launcher.sym} 625 970 0 0 {name=etapa27_load descr="LOAD WAVES" tclcommand="xschem raw_clear; xschem redraw"}
T {Transitorio · Entrada A · Tiempo (s) / Tensión (V)} 0 1013 0 0 0.31 0.31 {layer=4}
B 2 0 1040 660 1285 {flags=graph
y1=-0.15
y2=1.95
ypos1=0.17
ypos2=1.03
x1=0
x2=6.4e-07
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
node="a3
a2
a1
a0"
rawfile=$netlist_dir/latest/TB_CMP4.raw
sim_type=tran
autoload=1}
T {Transitorio · Entrada B · Tiempo (s) / Tensión (V)} 725 1013 0 0 0.31 0.31 {layer=4}
B 2 725 1040 1385 1285 {flags=graph
y1=-0.15
y2=1.95
ypos1=0.17
ypos2=1.03
x1=0
x2=6.4e-07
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
node="b3
b2
b1
b0"
rawfile=$netlist_dir/latest/TB_CMP4.raw
sim_type=tran
autoload=1}
T {Transitorio · Salidas · Tiempo (s) / Tensión (V)} 0 1313 0 0 0.31 0.31 {layer=4}
B 2 0 1340 660 1585 {flags=graph
y1=-0.15
y2=1.95
ypos1=0.17
ypos2=0.82
x1=0
x2=6.4e-07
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
color="4 6 15"
node="gt
eq
lt"
rawfile=$netlist_dir/latest/TB_CMP4.raw
sim_type=tran
autoload=1}
