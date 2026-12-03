v {xschem version=3.4.8RC file_version=1.3}
G {}
K {}
V {}
S {}
F {}
E {}
T {Latch D activo en HIGH} 0 -145 0 0 0.48 0.48 {}
C {ipin.sym} 20 -60 0 0 {name=p1 lab=D}
C {ipin.sym} 150 -60 0 0 {name=p2 lab=EN}
C {opin.sym} 280 -60 0 0 {name=p3 lab=Q}
C {opin.sym} 410 -60 0 0 {name=p4 lab=Qbar}
C {iopin.sym} 540 -60 0 0 {name=p5 lab=VDD}
C {iopin.sym} 670 -60 0 0 {name=p6 lab=GND}
T {S = EN AND D     R = EN AND NOT(D)} 20 60 0 0 0.28 0.28 {}
C {inver.sym} 220 470 0 0 {name=xNotD}
N 50 470 100 470 {lab=D}
C {lab_pin.sym} 50 470 0 0 {name=l1 lab=D}
N 220 330 220 370 {lab=VDD}
C {lab_pin.sym} 220 330 0 0 {name=l2 lab=VDD}
N 220 570 220 610 {lab=GND}
C {lab_pin.sym} 220 610 0 0 {name=l3 lab=GND}
N 340 470 390 470 {lab=DB}
C {lab_pin.sym} 390 470 0 1 {name=l4 lab=DB}
C {AND2_COMPACT.sym} 710 230 0 0 {name=xGateS}
N 510 210 560 210 {lab=D}
C {lab_pin.sym} 510 210 0 0 {name=l5 lab=D}
N 510 250 560 250 {lab=EN}
C {lab_pin.sym} 510 250 0 0 {name=l6 lab=EN}
N 860 230 910 230 {lab=S}
C {lab_pin.sym} 910 230 0 1 {name=l7 lab=S}
N 710 120 710 160 {lab=VDD}
C {lab_pin.sym} 710 120 0 0 {name=l8 lab=VDD}
N 710 300 710 340 {lab=GND}
C {lab_pin.sym} 710 340 0 0 {name=l9 lab=GND}
C {AND2_COMPACT.sym} 710 470 0 0 {name=xGateR}
N 510 450 560 450 {lab=DB}
C {lab_pin.sym} 510 450 0 0 {name=l10 lab=DB}
N 510 490 560 490 {lab=EN}
C {lab_pin.sym} 510 490 0 0 {name=l11 lab=EN}
N 860 470 910 470 {lab=R}
C {lab_pin.sym} 910 470 0 1 {name=l12 lab=R}
N 710 360 710 400 {lab=VDD}
C {lab_pin.sym} 710 360 0 0 {name=l13 lab=VDD}
N 710 540 710 580 {lab=GND}
C {lab_pin.sym} 710 580 0 0 {name=l14 lab=GND}
C {LATCH_SR.sym} 1210 345 0 0 {name=xSR}
N 1040 325 1090 325 {lab=S}
C {lab_pin.sym} 1040 325 0 0 {name=l15 lab=S}
N 1040 365 1090 365 {lab=R}
C {lab_pin.sym} 1040 365 0 0 {name=l16 lab=R}
N 1330 325 1380 325 {lab=Q}
C {lab_pin.sym} 1380 325 0 1 {name=l17 lab=Q}
N 1330 365 1380 365 {lab=Qbar}
C {lab_pin.sym} 1380 365 0 1 {name=l18 lab=Qbar}
N 1210 205 1210 245 {lab=VDD}
C {lab_pin.sym} 1210 205 0 0 {name=l19 lab=VDD}
N 1210 445 1210 485 {lab=GND}
C {lab_pin.sym} 1210 485 0 0 {name=l20 lab=GND}
