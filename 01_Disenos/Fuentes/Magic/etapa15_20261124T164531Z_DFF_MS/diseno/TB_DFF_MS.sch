v {xschem version=3.4.8RC file_version=1.3}
G {}
K {}
V {}
S {}
F {}
E {}
T {Banco funcional del Flip-Flop D} 0 -145 0 0 0.48 0.48 {}
C {DFF_MS.sym} 700 290 0 0 {name=xDUT}
N 530 270 580 270 {lab=D}
C {lab_pin.sym} 530 270 0 0 {name=l1 lab=D}
N 530 310 580 310 {lab=CLK}
C {lab_pin.sym} 530 310 0 0 {name=l2 lab=CLK}
N 820 270 870 270 {lab=Q}
C {lab_pin.sym} 870 270 0 1 {name=l3 lab=Q}
N 820 310 870 310 {lab=Qbar}
C {lab_pin.sym} 870 310 0 1 {name=l4 lab=Qbar}
N 700 150 700 190 {lab=VDD}
C {lab_pin.sym} 700 150 0 0 {name=l5 lab=VDD}
N 700 390 700 430 {lab=0}
C {lab_pin.sym} 700 430 0 0 {name=l6 lab=0}
C {vsource.sym} 130 40 0 0 {name=VD value="PWL(0 0 23.950000n 0 24.050000n 1.8 25.950000n 1.8 26.050000n 0 31.950000n 0 32.050000n 1.8 43.950000n 1.8 44.050000n 0 45.950000n 0 46.050000n 1.8 51.950000n 1.8 52.050000n 0 63.950000n 0 64.050000n 1.8 65.950000n 1.8 66.050000n 0 71.950000n 0 72.050000n 1.8 83.950000n 1.8 84.050000n 0 85.950000n 0 86.050000n 1.8 89.990000n 1.8 90.090000n 0 103.950000n 0 104.050000n 1.8 105.950000n 1.8 106.050000n 0 111.950000n 0 112.050000n 1.8 123.950000n 1.8 124.050000n 0 125.950000n 0 126.050000n 1.8 131.950000n 1.8 132.050000n 0 143.950000n 0 144.050000n 1.8 145.950000n 1.8 146.050000n 0 151.950000n 0 152.050000n 1.8 163.950000n 1.8 164.050000n 0 165.950000n 0 166.050000n 1.8 173.950000n 1.8 174.050000n 0 175.950000n 0 176.050000n 1.8 183.950000n 1.8 184.050000n 0 185.950000n 0 186.050000n 1.8 194.950000n 1.8 195.050000n 0)" hide_texts=true}
C {lab_pin.sym} 130 10 0 0 {name=l7 lab=D}
C {gnd.sym} 130 70 0 0 {name=g0 lab=0}
C {vsource.sym} 130 160 0 0 {name=VCLK value="PWL(0 0 19.950000n 0 20.050000n 1.8 29.950000n 1.8 30.050000n 0 39.950000n 0 40.050000n 1.8 49.950000n 1.8 50.050000n 0 59.950000n 0 60.050000n 1.8 69.950000n 1.8 70.050000n 0 79.950000n 0 80.050000n 1.8 89.950000n 1.8 90.050000n 0 99.950000n 0 100.050000n 1.8 109.950000n 1.8 110.050000n 0 119.950000n 0 120.050000n 1.8 129.950000n 1.8 130.050000n 0 139.950000n 0 140.050000n 1.8 149.950000n 1.8 150.050000n 0 159.950000n 0 160.050000n 1.8 169.950000n 1.8 170.050000n 0 179.950000n 0 180.050000n 1.8 189.950000n 1.8 190.050000n 0)" hide_texts=true}
C {lab_pin.sym} 130 130 0 0 {name=l8 lab=CLK}
C {gnd.sym} 130 190 0 0 {name=g1 lab=0}
C {vsource.sym} 130 280 0 0 {name=VVDD value="1.8" hide_texts=true}
C {lab_pin.sym} 130 250 0 0 {name=l9 lab=VDD}
C {gnd.sym} 130 310 0 0 {name=g2 lab=0}
C {capa.sym} 970 250 0 0 {name=CQ value=10f m=1}
C {lab_pin.sym} 970 220 0 0 {name=l10 lab=Q}
C {gnd.sym} 970 280 0 0 {name=gc0 lab=0}
C {capa.sym} 1160 250 0 0 {name=CQbar value=10f m=1}
C {lab_pin.sym} 1160 220 0 0 {name=l11 lab=Qbar}
C {gnd.sym} 1160 280 0 0 {name=gc1 lab=0}
C {code_shown.sym} 10 470 0 0 {name=SIM only_toplevel=true value=".lib /usr/local/share/pdk/sky130A/libs.tech/ngspice/sky130.lib.spice tt
.temp 27
.options reltol=1e-5 abstol=1e-13 vntol=1e-7
.control
set wr_singlescale
set wr_vecnames
set numdgt=13
save v(d) v(clk) v(q) v(qbar)
tran 0.005n 205n 0 0.005n
wrdata ondas.tsv v(d) v(clk) v(q) v(qbar)
write TB_DFF_MS.raw v(d) v(clk) v(q) v(qbar)
quit
.endc"}

T {Ondas de la simulación · Actividad 18} 0 764 0 0 0.5 0.5 {layer=4}
C {devices/launcher.sym} 625 780 0 0 {name=etapa27_load descr="LOAD WAVES" tclcommand="xschem raw_clear; xschem redraw"}
T {Transitorio · Entradas · Tiempo (s) / Tensión (V)} 0 823 0 0 0.31 0.31 {layer=4}
B 2 0 850 660 1095 {flags=graph
y1=-0.15
y2=1.95
ypos1=0.17
ypos2=0.61
x1=0
x2=2.05e-07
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
node="d
clk"
rawfile=$netlist_dir/latest/TB_DFF_MS.raw
sim_type=tran
autoload=1}
T {Transitorio · Salidas · Tiempo (s) / Tensión (V)} 725 823 0 0 0.31 0.31 {layer=4}
B 2 725 850 1385 1095 {flags=graph
y1=-0.15
y2=1.95
ypos1=0.17
ypos2=0.61
x1=0
x2=2.05e-07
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
node="q
qbar"
rawfile=$netlist_dir/latest/TB_DFF_MS.raw
sim_type=tran
autoload=1}
