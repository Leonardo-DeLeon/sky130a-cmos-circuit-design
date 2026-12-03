v {xschem version=3.4.8RC file_version=1.3}
G {}
K {}
V {}
S {}
F {}
E {}
T {Comparador de un bit SKY130A} 0 -200 0 0 0.52 0.52 {}
T {GT = A · !B     EQ = XNOR(A,B)     LT = !A · B} 0 -140 0 0 0.30 0.30 {}
C {ipin.sym} 0 0 0 0 {name=p1 lab=A}
C {ipin.sym} 110 0 0 0 {name=p2 lab=B}
C {opin.sym} 220 0 0 0 {name=p3 lab=GT}
C {opin.sym} 330 0 0 0 {name=p4 lab=EQ}
C {opin.sym} 440 0 0 0 {name=p5 lab=LT}
C {iopin.sym} 550 0 0 0 {name=p6 lab=VDD}
C {iopin.sym} 660 0 0 0 {name=p7 lab=GND}
C {inver.sym} 270 325 0 0 {name=xIA}
N 100 325 150 325 {lab=A}
C {lab_pin.sym} 100 325 0 0 {name=l1 lab=A}
N 270 193 270 225 {lab=VDD}
C {lab_pin.sym} 270 193 0 0 {name=l2 lab=VDD}
N 270 425 270 457 {lab=GND}
C {lab_pin.sym} 270 457 0 0 {name=l3 lab=GND}
N 390 325 440 325 {lab=nA}
C {lab_pin.sym} 440 325 0 1 {name=l4 lab=nA}
C {inver.sym} 270 700 0 0 {name=xIB}
N 100 700 150 700 {lab=B}
C {lab_pin.sym} 100 700 0 0 {name=l5 lab=B}
N 270 568 270 600 {lab=VDD}
C {lab_pin.sym} 270 568 0 0 {name=l6 lab=VDD}
N 270 800 270 832 {lab=GND}
C {lab_pin.sym} 270 832 0 0 {name=l7 lab=GND}
N 390 700 440 700 {lab=nB}
C {lab_pin.sym} 440 700 0 1 {name=l8 lab=nB}
C {XNOR2.sym} 700 520 0 0 {name=xEQ}
N 600 490 650 490 {lab=A}
C {lab_pin.sym} 600 490 0 0 {name=l9 lab=A}
N 600 550 650 550 {lab=B}
C {lab_pin.sym} 600 550 0 0 {name=l10 lab=B}
N 750 420 800 420 {lab=VDD}
C {lab_pin.sym} 800 420 0 1 {name=l11 lab=VDD}
N 750 620 800 620 {lab=GND}
C {lab_pin.sym} 800 620 0 1 {name=l12 lab=GND}
N 940 520 990 520 {lab=EQ}
C {lab_pin.sym} 990 520 0 1 {name=l13 lab=EQ}
C {AND2_COMPACT.sym} 1220 325 0 0 {name=xGT}
N 1020 305 1070 305 {lab=A}
C {lab_pin.sym} 1020 305 0 0 {name=l14 lab=A}
N 1020 345 1070 345 {lab=nB}
C {lab_pin.sym} 1020 345 0 0 {name=l15 lab=nB}
N 1370 325 1420 325 {lab=GT}
C {lab_pin.sym} 1420 325 0 1 {name=l16 lab=GT}
N 1220 223 1220 255 {lab=VDD}
C {lab_pin.sym} 1220 223 0 0 {name=l17 lab=VDD}
N 1220 395 1220 427 {lab=GND}
C {lab_pin.sym} 1220 427 0 0 {name=l18 lab=GND}
C {AND2_COMPACT.sym} 1220 700 0 0 {name=xLT}
N 1020 680 1070 680 {lab=nA}
C {lab_pin.sym} 1020 680 0 0 {name=l19 lab=nA}
N 1020 720 1070 720 {lab=B}
C {lab_pin.sym} 1020 720 0 0 {name=l20 lab=B}
N 1370 700 1420 700 {lab=LT}
C {lab_pin.sym} 1420 700 0 1 {name=l21 lab=LT}
N 1220 598 1220 630 {lab=VDD}
C {lab_pin.sym} 1220 598 0 0 {name=l22 lab=VDD}
N 1220 770 1220 802 {lab=GND}
C {lab_pin.sym} 1220 802 0 0 {name=l23 lab=GND}
