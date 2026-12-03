v {xschem version=3.4.8RC file_version=1.3}
G {}
K {}
V {}
S {}
F {}
E {}
T {Flip-Flop D maestro-esclavo por flanco ascendente} 0 -145 0 0 0.48 0.48 {}
C {ipin.sym} 20 -60 0 0 {name=p1 lab=D}
C {ipin.sym} 150 -60 0 0 {name=p2 lab=CLK}
C {opin.sym} 280 -60 0 0 {name=p3 lab=Q}
C {opin.sym} 410 -60 0 0 {name=p4 lab=Qbar}
C {iopin.sym} 540 -60 0 0 {name=p5 lab=VDD}
C {iopin.sym} 670 -60 0 0 {name=p6 lab=GND}
T {Variante de comparación con EN_M = NOT(CLK) y EN_S = CLK} 20 45 0 0 0.28 0.28 {}
C {inver.sym} 220 235 0 0 {name=xClock1}
N 50 235 100 235 {lab=CLK}
C {lab_pin.sym} 50 235 0 0 {name=l1 lab=CLK}
N 220 95 220 135 {lab=VDD}
C {lab_pin.sym} 220 95 0 0 {name=l2 lab=VDD}
N 220 335 220 375 {lab=GND}
C {lab_pin.sym} 220 375 0 0 {name=l3 lab=GND}
N 340 235 390 235 {lab=EN_M}
C {lab_pin.sym} 390 235 0 1 {name=l4 lab=EN_M}
T {Maestro transparente durante fase baja} 20 1115 0 0 0.28 0.28 {}
T {Esclavo transparente durante fase alta} 530 1115 0 0 0.28 0.28 {}
C {LATCH_D.sym} 220 1320 0 0 {name=xMaster}
N 50 1300 100 1300 {lab=D}
C {lab_pin.sym} 50 1300 0 0 {name=l5 lab=D}
N 50 1340 100 1340 {lab=EN_M}
C {lab_pin.sym} 50 1340 0 0 {name=l6 lab=EN_M}
N 340 1300 390 1300 {lab=QM}
C {lab_pin.sym} 390 1300 0 1 {name=l7 lab=QM}
N 340 1340 390 1340 {lab=QMB}
C {lab_pin.sym} 390 1340 0 1 {name=l8 lab=QMB}
N 220 1180 220 1220 {lab=VDD}
C {lab_pin.sym} 220 1180 0 0 {name=l9 lab=VDD}
N 220 1420 220 1460 {lab=GND}
C {lab_pin.sym} 220 1460 0 0 {name=l10 lab=GND}
C {LATCH_D.sym} 730 1320 0 0 {name=xSlave}
N 560 1300 610 1300 {lab=QM}
C {lab_pin.sym} 560 1300 0 0 {name=l11 lab=QM}
N 560 1340 610 1340 {lab=CLK}
C {lab_pin.sym} 560 1340 0 0 {name=l12 lab=CLK}
N 850 1300 900 1300 {lab=Q}
C {lab_pin.sym} 900 1300 0 1 {name=l13 lab=Q}
N 850 1340 900 1340 {lab=Qbar}
C {lab_pin.sym} 900 1340 0 1 {name=l14 lab=Qbar}
N 730 1180 730 1220 {lab=VDD}
C {lab_pin.sym} 730 1180 0 0 {name=l15 lab=VDD}
N 730 1420 730 1460 {lab=GND}
C {lab_pin.sym} 730 1460 0 0 {name=l16 lab=GND}
