v {xschem version=3.4.8RC file_version=1.3}
G {}
K {}
V {}
S {}
F {}
E {}
T {Banco transitorio del RCA4} 0 -200 0 0 0.52 0.52 {}
T {TT, 1.8 V, 27 °C, 10 fF por salida externa. 25 transiciones del lote 02.} 0 -140 0 0 0.30 0.30 {}
C {RCA4.sym} 600 410 0 0 {name=xDUT}
N 390 250 440 250 {lab=A0}
C {lab_pin.sym} 390 250 0 0 {name=l1 lab=A0}
N 390 290 440 290 {lab=A1}
C {lab_pin.sym} 390 290 0 0 {name=l2 lab=A1}
N 390 330 440 330 {lab=A2}
C {lab_pin.sym} 390 330 0 0 {name=l3 lab=A2}
N 390 370 440 370 {lab=A3}
C {lab_pin.sym} 390 370 0 0 {name=l4 lab=A3}
N 390 410 440 410 {lab=B0}
C {lab_pin.sym} 390 410 0 0 {name=l5 lab=B0}
N 390 450 440 450 {lab=B1}
C {lab_pin.sym} 390 450 0 0 {name=l6 lab=B1}
N 390 490 440 490 {lab=B2}
C {lab_pin.sym} 390 490 0 0 {name=l7 lab=B2}
N 390 530 440 530 {lab=B3}
C {lab_pin.sym} 390 530 0 0 {name=l8 lab=B3}
N 390 570 440 570 {lab=Cin}
C {lab_pin.sym} 390 570 0 0 {name=l9 lab=Cin}
N 760 330 810 330 {lab=S0}
C {lab_pin.sym} 810 330 0 1 {name=l10 lab=S0}
N 760 370 810 370 {lab=S1}
C {lab_pin.sym} 810 370 0 1 {name=l11 lab=S1}
N 760 410 810 410 {lab=S2}
C {lab_pin.sym} 810 410 0 1 {name=l12 lab=S2}
N 760 450 810 450 {lab=S3}
C {lab_pin.sym} 810 450 0 1 {name=l13 lab=S3}
N 760 490 810 490 {lab=Cout}
C {lab_pin.sym} 810 490 0 1 {name=l14 lab=Cout}
N 600 158 600 190 {lab=VDD}
C {lab_pin.sym} 600 158 0 0 {name=l15 lab=VDD}
N 600 630 600 662 {lab=0}
C {lab_pin.sym} 600 662 0 0 {name=l16 lab=0}
C {vsource.sym} 75 135 0 0 {name=VA0 value="PWL(0p 1.8 20000p 1.8 20100p 0 40000p 0 40100p 1.8 180000p 1.8 180100p 0 200000p 0 200100p 1.8 340000p 1.8
+ 340100p 0 360000p 0 360100p 1.8 500000p 1.8 500100p 0 520000p 0 520100p 1.8 660000p 1.8 660100p 0 680000p 0
+ 680100p 1.8 820000p 1.8 820100p 0 840000p 0 840100p 1.8 980000p 1.8 980100p 0)" hide_texts=true}
N 33 105 75 105 {lab=A0}
C {lab_pin.sym} 33 105 0 0 {name=l17 lab=A0}
C {gnd.sym} 75 165 0 0 {name=g0 lab=0}
C {vsource.sym} 75 255 0 0 {name=VA1 value="PWL(0p 1.8 80000p 1.8 80100p 0 240000p 0 240100p 1.8 400000p 1.8 400100p 0 560000p 0 560100p 1.8 720000p 1.8
+ 720100p 0 880000p 0 880100p 1.8)" hide_texts=true}
N 33 225 75 225 {lab=A1}
C {lab_pin.sym} 33 225 0 0 {name=l18 lab=A1}
C {gnd.sym} 75 285 0 0 {name=g1 lab=0}
C {vsource.sym} 75 375 0 0 {name=VA2 value="PWL(0p 0 80000p 0 80100p 1.8 400000p 1.8 400100p 0 720000p 0 720100p 1.8)" hide_texts=true}
N 33 345 75 345 {lab=A2}
C {lab_pin.sym} 33 345 0 0 {name=l19 lab=A2}
C {gnd.sym} 75 405 0 0 {name=g2 lab=0}
C {vsource.sym} 75 495 0 0 {name=VA3 value="PWL(0p 0 400000p 0 400100p 1.8)" hide_texts=true}
N 33 465 75 465 {lab=A3}
C {lab_pin.sym} 33 465 0 0 {name=l20 lab=A3}
C {gnd.sym} 75 525 0 0 {name=g3 lab=0}
C {vsource.sym} 75 615 0 0 {name=VB0 value="PWL(0p 1.8 40000p 1.8 40100p 0 60000p 0 60100p 1.8 100000p 1.8 100100p 0 140000p 0 140100p 1.8 200000p 1.8
+ 200100p 0 220000p 0 220100p 1.8 260000p 1.8 260100p 0 300000p 0 300100p 1.8 360000p 1.8 360100p 0 380000p 0
+ 380100p 1.8 420000p 1.8 420100p 0 460000p 0 460100p 1.8 520000p 1.8 520100p 0 540000p 0 540100p 1.8 580000p 1.8
+ 580100p 0 620000p 0 620100p 1.8 680000p 1.8 680100p 0 700000p 0 700100p 1.8 740000p 1.8 740100p 0 780000p 0
+ 780100p 1.8 840000p 1.8 840100p 0 860000p 0 860100p 1.8 900000p 1.8 900100p 0 940000p 0 940100p 1.8)" hide_texts=true}
N 33 585 75 585 {lab=B0}
C {lab_pin.sym} 33 585 0 0 {name=l21 lab=B0}
C {gnd.sym} 75 645 0 0 {name=g4 lab=0}
C {vsource.sym} 280 135 0 0 {name=VB1 value="PWL(0p 0 80000p 0 80100p 1.8 240000p 1.8 240100p 0 400000p 0 400100p 1.8 560000p 1.8 560100p 0 720000p 0
+ 720100p 1.8 880000p 1.8 880100p 0)" hide_texts=true}
N 238 105 280 105 {lab=B1}
C {lab_pin.sym} 238 105 0 0 {name=l22 lab=B1}
C {gnd.sym} 280 165 0 0 {name=g5 lab=0}
C {vsource.sym} 280 255 0 0 {name=VB2 value="PWL(0p 1.8 80000p 1.8 80100p 0 400000p 0 400100p 1.8 720000p 1.8 720100p 0)" hide_texts=true}
N 238 225 280 225 {lab=B2}
C {lab_pin.sym} 238 225 0 0 {name=l23 lab=B2}
C {gnd.sym} 280 285 0 0 {name=g6 lab=0}
C {vsource.sym} 280 375 0 0 {name=VB3 value="PWL(0p 1.8 400000p 1.8 400100p 0)" hide_texts=true}
N 238 345 280 345 {lab=B3}
C {lab_pin.sym} 238 345 0 0 {name=l24 lab=B3}
C {gnd.sym} 280 405 0 0 {name=g7 lab=0}
C {vsource.sym} 280 495 0 0 {name=VCin value="PWL(0p 1.8 40000p 1.8 40100p 0 80000p 0 80100p 1.8 200000p 1.8 200100p 0 240000p 0 240100p 1.8 360000p 1.8
+ 360100p 0 400000p 0 400100p 1.8 520000p 1.8 520100p 0 560000p 0 560100p 1.8 680000p 1.8 680100p 0 720000p 0
+ 720100p 1.8 840000p 1.8 840100p 0 880000p 0 880100p 1.8)" hide_texts=true}
N 238 465 280 465 {lab=Cin}
C {lab_pin.sym} 238 465 0 0 {name=l25 lab=Cin}
C {gnd.sym} 280 525 0 0 {name=g8 lab=0}
C {vsource.sym} 280 615 0 0 {name=VVDD value="1.8" hide_texts=true}
N 238 585 280 585 {lab=VDD}
C {lab_pin.sym} 238 585 0 0 {name=l26 lab=VDD}
C {gnd.sym} 280 645 0 0 {name=g9 lab=0}
C {capa.sym} 890 250 0 0 {name=CLS0 m=1 value=10f}
N 848 220 890 220 {lab=S0}
C {lab_pin.sym} 848 220 0 0 {name=l27 lab=S0}
C {gnd.sym} 890 280 0 0 {name=gc0 lab=0}
C {capa.sym} 1040 250 0 0 {name=CLS1 m=1 value=10f}
N 998 220 1040 220 {lab=S1}
C {lab_pin.sym} 998 220 0 0 {name=l28 lab=S1}
C {gnd.sym} 1040 280 0 0 {name=gc1 lab=0}
C {capa.sym} 1190 250 0 0 {name=CLS2 m=1 value=10f}
N 1148 220 1190 220 {lab=S2}
C {lab_pin.sym} 1148 220 0 0 {name=l29 lab=S2}
C {gnd.sym} 1190 280 0 0 {name=gc2 lab=0}
C {capa.sym} 1340 250 0 0 {name=CLS3 m=1 value=10f}
N 1298 220 1340 220 {lab=S3}
C {lab_pin.sym} 1298 220 0 0 {name=l30 lab=S3}
C {gnd.sym} 1340 280 0 0 {name=gc3 lab=0}
C {capa.sym} 1490 250 0 0 {name=CLCout m=1 value=10f}
N 1448 220 1490 220 {lab=Cout}
C {lab_pin.sym} 1448 220 0 0 {name=l31 lab=Cout}
C {gnd.sym} 1490 280 0 0 {name=gc4 lab=0}
C {code.sym} 950 405 0 0 {name=SIM only_toplevel=true value=".lib /usr/local/share/pdk/sky130A/libs.tech/ngspice/sky130.lib.spice tt
.temp 27
.control
set wr_singlescale
set numdgt=12
set wr_vecnames
tran 10p 1000000p 0 10p
wrdata TB_RCA4_tran.tsv v(A0) v(A1) v(A2) v(A3) v(B0) v(B1) v(B2) v(B3) v(Cin) v(S0) v(S1) v(S2) v(S3) v(Cout) v(xdut.c1) v(xdut.c2) v(xdut.c3)
write TB_RCA4.raw v(a0) v(a1) v(a2) v(a3) v(b0) v(b1) v(b2) v(b3) v(cin) v(cout) v(s0) v(s1) v(s2) v(s3)
quit
.endc"}

T {Ondas de la simulación · Actividad 14} 0 964 0 0 0.5 0.5 {layer=4}
C {devices/launcher.sym} 625 980 0 0 {name=etapa27_load descr="LOAD WAVES" tclcommand="xschem raw_clear; xschem redraw"}
T {Transitorio · Entrada A · Tiempo (s) / Tensión (V)} 0 1023 0 0 0.31 0.31 {layer=4}
B 2 0 1050 660 1295 {flags=graph
y1=-0.15
y2=1.95
ypos1=0.17
ypos2=1.03
x1=0
x2=1e-06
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
node="a0
a1
a2
a3"
rawfile=$netlist_dir/latest/TB_RCA4.raw
sim_type=tran
autoload=1}
T {Transitorio · Entrada B · Tiempo (s) / Tensión (V)} 725 1023 0 0 0.31 0.31 {layer=4}
B 2 725 1050 1385 1295 {flags=graph
y1=-0.15
y2=1.95
ypos1=0.17
ypos2=1.03
x1=0
x2=1e-06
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
node="b0
b1
b2
b3"
rawfile=$netlist_dir/latest/TB_RCA4.raw
sim_type=tran
autoload=1}
T {Transitorio · Acarreo · Tiempo (s) / Tensión (V)} 0 1323 0 0 0.31 0.31 {layer=4}
B 2 0 1350 660 1595 {flags=graph
y1=-0.15
y2=1.95
ypos1=0.17
ypos2=0.61
x1=0
x2=1e-06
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
node="cin
cout"
rawfile=$netlist_dir/latest/TB_RCA4.raw
sim_type=tran
autoload=1}
T {Transitorio · Suma · Tiempo (s) / Tensión (V)} 725 1323 0 0 0.31 0.31 {layer=4}
B 2 725 1350 1385 1595 {flags=graph
y1=-0.15
y2=1.95
ypos1=0.17
ypos2=1.03
x1=0
x2=1e-06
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
node="s0
s1
s2
s3"
rawfile=$netlist_dir/latest/TB_RCA4.raw
sim_type=tran
autoload=1}
