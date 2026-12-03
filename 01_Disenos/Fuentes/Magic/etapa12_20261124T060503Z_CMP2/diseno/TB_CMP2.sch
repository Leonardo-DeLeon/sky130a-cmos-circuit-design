v {xschem version=3.4.8RC file_version=1.3}
G {}
K {}
V {}
S {}
F {}
E {}
T {Banco transitorio del CMP2} 0 -200 0 0 0.52 0.52 {}
T {TT, 1.8 V, 27 °C, 10 fF por salida externa. 28 transiciones del lote 03.} 0 -140 0 0 0.30 0.30 {}
C {CMP2.sym} 600 410 0 0 {name=xDUT}
N 390 350 440 350 {lab=A1}
C {lab_pin.sym} 390 350 0 0 {name=l1 lab=A1}
N 390 390 440 390 {lab=A0}
C {lab_pin.sym} 390 390 0 0 {name=l2 lab=A0}
N 390 430 440 430 {lab=B1}
C {lab_pin.sym} 390 430 0 0 {name=l3 lab=B1}
N 390 470 440 470 {lab=B0}
C {lab_pin.sym} 390 470 0 0 {name=l4 lab=B0}
N 760 350 810 350 {lab=GT}
C {lab_pin.sym} 810 350 0 1 {name=l5 lab=GT}
N 760 410 810 410 {lab=EQ}
C {lab_pin.sym} 810 410 0 1 {name=l6 lab=EQ}
N 760 470 810 470 {lab=LT}
C {lab_pin.sym} 810 470 0 1 {name=l7 lab=LT}
N 600 253 600 285 {lab=VDD}
C {lab_pin.sym} 600 253 0 0 {name=l8 lab=VDD}
N 600 535 600 567 {lab=0}
C {lab_pin.sym} 600 567 0 0 {name=l9 lab=0}
C {vsource.sym} 75 135 0 0 {name=VA1 value="PWL(0p 0 20360p 0 20460p 1.8 60000p 1.8 60100p 0 80000p 0 80100p 1.8 100000p 1.8 100100p 0 120000p 0
+ 120100p 1.8 140360p 1.8 140460p 0 180000p 0 180100p 1.8 200000p 1.8 200100p 0 220000p 0 220100p 1.8 240000p 1.8
+ 240100p 0 260360p 0 260460p 1.8 300000p 1.8 300100p 0 320000p 0 320100p 1.8 340000p 1.8 340100p 0 360000p 0
+ 360100p 1.8 380360p 1.8 380460p 0 420000p 0 420100p 1.8 440000p 1.8 440100p 0 460000p 0 460100p 1.8 480000p 1.8
+ 480100p 0 500240p 0 500340p 1.8 540000p 1.8 540100p 0 560000p 0 560100p 1.8 580000p 1.8 580100p 0 600000p 0
+ 600100p 1.8 620240p 1.8 620340p 0 880000p 0 880100p 1.8)" hide_texts=true}
N 33 105 75 105 {lab=A1}
C {lab_pin.sym} 33 105 0 0 {name=l10 lab=A1}
C {gnd.sym} 75 165 0 0 {name=g0 lab=0}
C {vsource.sym} 75 255 0 0 {name=VA0 value="PWL(0p 1.8 20240p 1.8 20340p 0 60000p 0 60100p 1.8 80000p 1.8 80100p 0 100120p 0 100220p 1.8 120000p 1.8
+ 120100p 0 140240p 0 140340p 1.8 180000p 1.8 180100p 0 200000p 0 200100p 1.8 220120p 1.8 220220p 0 240000p 0
+ 240100p 1.8 260240p 1.8 260340p 0 300000p 0 300100p 1.8 320000p 1.8 320100p 0 340120p 0 340220p 1.8 360000p 1.8
+ 360100p 0 380240p 0 380340p 1.8 400000p 1.8 400100p 0 660000p 0 660100p 1.8 680000p 1.8 680100p 0 700000p 0
+ 700100p 1.8 720000p 1.8 720100p 0 740120p 0 740220p 1.8 780000p 1.8 780100p 0 800000p 0 800100p 1.8 820000p 1.8
+ 820100p 0 840000p 0 840100p 1.8 860120p 1.8 860220p 0 900000p 0 900100p 1.8 920000p 1.8 920100p 0 940000p 0
+ 940100p 1.8 960000p 1.8 960100p 0 980120p 0 980220p 1.8 1020000p 1.8 1020100p 0 1040000p 0 1040100p 1.8 1060000p 1.8
+ 1060100p 0 1080000p 0 1080100p 1.8 1100120p 1.8 1100220p 0)" hide_texts=true}
N 33 225 75 225 {lab=A0}
C {lab_pin.sym} 33 225 0 0 {name=l11 lab=A0}
C {gnd.sym} 75 285 0 0 {name=g1 lab=0}
C {vsource.sym} 75 375 0 0 {name=VB1 value="PWL(0p 1.8 20120p 1.8 20220p 0 60000p 0 60100p 1.8 80000p 1.8 80100p 0 100240p 0 100340p 1.8 120000p 1.8
+ 120100p 0 140120p 0 140220p 1.8 160000p 1.8 160100p 0 180000p 0 180100p 1.8 200000p 1.8 200100p 0 220240p 0
+ 220340p 1.8 240000p 1.8 240100p 0 260120p 0 260220p 1.8 300000p 1.8 300100p 0 320000p 0 320100p 1.8 340240p 1.8
+ 340340p 0 360000p 0 360100p 1.8 380120p 1.8 380220p 0 420000p 0 420100p 1.8 440000p 1.8 440100p 0 460120p 0
+ 460220p 1.8 480000p 1.8 480100p 0 500120p 0 500220p 1.8 540000p 1.8 540100p 0 560000p 0 560100p 1.8 580120p 1.8
+ 580220p 0 600000p 0 600100p 1.8 620120p 1.8 620220p 0 640000p 0 640100p 1.8 880000p 1.8 880100p 0)" hide_texts=true}
N 33 345 75 345 {lab=B1}
C {lab_pin.sym} 33 345 0 0 {name=l12 lab=B1}
C {gnd.sym} 75 405 0 0 {name=g2 lab=0}
C {vsource.sym} 75 495 0 0 {name=VB0 value="PWL(0p 0 20000p 0 20100p 1.8 60000p 1.8 60100p 0 80000p 0 80100p 1.8 100360p 1.8 100460p 0 120000p 0
+ 120100p 1.8 140000p 1.8 140100p 0 180000p 0 180100p 1.8 200000p 1.8 200100p 0 220360p 0 220460p 1.8 240000p 1.8
+ 240100p 0 260000p 0 260100p 1.8 300000p 1.8 300100p 0 320000p 0 320100p 1.8 340360p 1.8 340460p 0 360000p 0
+ 360100p 1.8 380000p 1.8 380100p 0 400000p 0 400100p 1.8 420000p 1.8 420100p 0 440000p 0 440100p 1.8 460240p 1.8
+ 460340p 0 480000p 0 480100p 1.8 500000p 1.8 500100p 0 540000p 0 540100p 1.8 560000p 1.8 560100p 0 580240p 0
+ 580340p 1.8 600000p 1.8 600100p 0 620000p 0 620100p 1.8 640000p 1.8 640100p 0 660000p 0 660100p 1.8 680000p 1.8
+ 680100p 0 700120p 0 700220p 1.8 720000p 1.8 720100p 0 740000p 0 740100p 1.8 780000p 1.8 780100p 0 800000p 0
+ 800100p 1.8 820120p 1.8 820220p 0 840000p 0 840100p 1.8 860000p 1.8 860100p 0 900000p 0 900100p 1.8 920000p 1.8
+ 920100p 0 940120p 0 940220p 1.8 960000p 1.8 960100p 0 980000p 0 980100p 1.8 1020000p 1.8 1020100p 0 1040000p 0
+ 1040100p 1.8 1060120p 1.8 1060220p 0 1080000p 0 1080100p 1.8 1100000p 1.8 1100100p 0)" hide_texts=true}
N 33 465 75 465 {lab=B0}
C {lab_pin.sym} 33 465 0 0 {name=l13 lab=B0}
C {gnd.sym} 75 525 0 0 {name=g3 lab=0}
C {vsource.sym} 75 615 0 0 {name=VVDD value="1.8" hide_texts=true}
N 33 585 75 585 {lab=VDD}
C {lab_pin.sym} 33 585 0 0 {name=l14 lab=VDD}
C {gnd.sym} 75 645 0 0 {name=g4 lab=0}
C {capa.sym} 890 250 0 0 {name=CLGT m=1 value=10f}
N 848 220 890 220 {lab=GT}
C {lab_pin.sym} 848 220 0 0 {name=l15 lab=GT}
C {gnd.sym} 890 280 0 0 {name=gc0 lab=0}
C {capa.sym} 1040 250 0 0 {name=CLEQ m=1 value=10f}
N 998 220 1040 220 {lab=EQ}
C {lab_pin.sym} 998 220 0 0 {name=l16 lab=EQ}
C {gnd.sym} 1040 280 0 0 {name=gc1 lab=0}
C {capa.sym} 1190 250 0 0 {name=CLLT m=1 value=10f}
N 1148 220 1190 220 {lab=LT}
C {lab_pin.sym} 1148 220 0 0 {name=l17 lab=LT}
C {gnd.sym} 1190 280 0 0 {name=gc2 lab=0}
C {code.sym} 950 405 0 0 {name=SIM only_toplevel=true value=".lib /usr/local/share/pdk/sky130A/libs.tech/ngspice/sky130.lib.spice tt
.temp 27
.control
set wr_singlescale
set numdgt=12
set wr_vecnames
tran 10p 1120000p 0 10p
wrdata TB_CMP2_tran.tsv v(A1) v(A0) v(B1) v(B0) v(GT) v(EQ) v(LT) v(xdut.e1) v(xdut.e0)
write TB_CMP2.raw V(A1) V(A0) V(B1) V(B0) V(GT) V(EQ) V(LT)
quit
.endc"}

T {Ondas de la simulación · Actividad 15} 0 944 0 0 0.5 0.5 {layer=4}
C {devices/launcher.sym} 625 960 0 0 {name=etapa27_load descr="LOAD WAVES" tclcommand="xschem raw_clear; xschem redraw"}
T {Transitorio · Entradas · Tiempo (s) / Tensión (V)} 0 1003 0 0 0.31 0.31 {layer=4}
B 2 0 1030 660 1275 {flags=graph
y1=-0.15
y2=1.95
ypos1=0.17
ypos2=1.03
x1=0
x2=1.12e-06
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
node="a1
a0
b1
b0"
rawfile=$netlist_dir/latest/TB_CMP2.raw
sim_type=tran
autoload=1}
T {Transitorio · Salidas · Tiempo (s) / Tensión (V)} 725 1003 0 0 0.31 0.31 {layer=4}
B 2 725 1030 1385 1275 {flags=graph
y1=-0.15
y2=1.95
ypos1=0.17
ypos2=0.82
x1=0
x2=1.12e-06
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
color="6 15 4"
node="gt
eq
lt"
rawfile=$netlist_dir/latest/TB_CMP2.raw
sim_type=tran
autoload=1}
