v {xschem version=3.4.8RC file_version=1.3}
G {}
K {}
V {}
S {}
F {}
E {}
T {Banco independiente · Medio sumador} 0 -200 0 0 0.52 0.52 {}
T {TT · 1.8 V · 27 °C · 10 fF por salida · 20 transiciones} 0 -140 0 0 0.30 0.30 {}
C {HALF_ADDER.sym} 510 250 0 0 {name=xDUT}
N 320 220 370 220 {lab=A}
C {lab_pin.sym} 320 220 0 0 {name=l1 lab=A}
N 320 280 370 280 {lab=B}
C {lab_pin.sym} 320 280 0 0 {name=l2 lab=B}
N 650 220 700 220 {lab=S}
C {lab_pin.sym} 700 220 0 1 {name=l3 lab=S}
N 650 280 700 280 {lab=C}
C {lab_pin.sym} 700 280 0 1 {name=l4 lab=C}
N 510 123 510 155 {lab=VDD}
C {lab_pin.sym} 510 123 0 0 {name=l5 lab=VDD}
N 510 345 510 377 {lab=0}
C {lab_pin.sym} 510 377 0 0 {name=l6 lab=0}
C {vsource.sym} 70 120 0 0 {name=VA value="PWL(0p 0 24000p 0 24100p 1.8 32000p 1.8 32100p 0 40000p 0 40100p 1.8 48000p 1.8 48100p 0 72000p 0 72100p 1.8 80000p 1.8 80100p 0 88000p 0 88100p 1.8 104000p 1.8 104100p 0 112000p 0 112100p 1.8 120000p 1.8 120100p 0 128000p 0 128100p 1.8 152000p 1.8 152100p 0 160000p 0 160100p 1.8 168000p 1.8 168100p 0 176000p 0 176100p 1.8 192000p 1.8 192100p 0 200000p 0 200100p 1.8 208000p 1.8 208100p 0 216000p 0 216100p 1.8 232000p 1.8 232100p 0 240000p 0 240100p 1.8 248000p 1.8 248100p 0 264120p 0 264220p 1.8 272000p 1.8 272100p 0 280120p 0 280220p 1.8 296120p 1.8 296220p 0 304000p 0 304100p 1.8 312120p 1.8 312220p 0)"}
N 28 90 70 90 {lab=A}
C {lab_pin.sym} 28 90 0 0 {name=l7 lab=A}
C {gnd.sym} 70 150 0 0 {name=g0 lab=0}
C {vsource.sym} 70 250 0 0 {name=VB value="PWL(0p 0 8000p 0 8100p 1.8 16000p 1.8 16100p 0 40000p 0 40100p 1.8 56000p 1.8 56100p 0 64000p 0 64100p 1.8 72000p 1.8 72100p 0 80000p 0 80100p 1.8 96000p 1.8 96100p 0 120000p 0 120100p 1.8 128000p 1.8 128100p 0 136000p 0 136100p 1.8 152000p 1.8 152100p 0 160000p 0 160100p 1.8 184000p 1.8 184100p 0 200120p 0 200220p 1.8 216120p 1.8 216220p 0 232120p 0 232220p 1.8 248120p 1.8 248220p 0 264000p 0 264100p 1.8 280000p 1.8 280100p 0 296000p 0 296100p 1.8 312000p 1.8 312100p 0)"}
N 28 220 70 220 {lab=B}
C {lab_pin.sym} 28 220 0 0 {name=l8 lab=B}
C {gnd.sym} 70 280 0 0 {name=g1 lab=0}
C {vsource.sym} 70 380 0 0 {name=VVDD value="1.8"}
N 28 350 70 350 {lab=VDD}
C {lab_pin.sym} 28 350 0 0 {name=l9 lab=VDD}
C {gnd.sym} 70 410 0 0 {name=g2 lab=0}
C {capa.sym} 920 250 0 0 {name=CLS m=1 value=10f}
N 878 220 920 220 {lab=S}
C {lab_pin.sym} 878 220 0 0 {name=l10 lab=S}
C {gnd.sym} 920 280 0 0 {name=gc0 lab=0}
C {capa.sym} 1095 250 0 0 {name=CLC m=1 value=10f}
N 1053 220 1095 220 {lab=C}
C {lab_pin.sym} 1053 220 0 0 {name=l11 lab=C}
C {gnd.sym} 1095 280 0 0 {name=gc1 lab=0}
C {code.sym} 920 405 0 0 {name=SIM only_toplevel=true value=".lib /usr/local/share/pdk/sky130A/libs.tech/ngspice/sky130.lib.spice tt
.temp 27
.control
set wr_singlescale
set numdgt=12
set wr_vecnames
tran 5p 320000p 0 5p
wrdata TB_HALF_ADDER_tran.tsv v(A) v(B) v(S) v(C) i(VVDD)
quit
.endc"}
