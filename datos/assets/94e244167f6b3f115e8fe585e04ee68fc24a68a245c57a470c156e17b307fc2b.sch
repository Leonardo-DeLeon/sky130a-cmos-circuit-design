v {xschem version=3.4.8RC file_version=1.3}
G {}
K {}
V {}
S {}
F {}
E {}
T {Comparador de cuatro bits SKY130A} 0 -200 0 0 0.52 0.52 {}
T {CMP2_H decide si los pares altos difieren. CMP2_L contribuye cuando EQ_H está alto.} 0 -140 0 0 0.30 0.30 {}
C {ipin.sym} 0 0 0 0 {name=p1 lab=A3}
C {ipin.sym} 110 0 0 0 {name=p2 lab=A2}
C {ipin.sym} 220 0 0 0 {name=p3 lab=A1}
C {ipin.sym} 330 0 0 0 {name=p4 lab=A0}
C {ipin.sym} 440 0 0 0 {name=p5 lab=B3}
C {ipin.sym} 550 0 0 0 {name=p6 lab=B2}
C {ipin.sym} 660 0 0 0 {name=p7 lab=B1}
C {ipin.sym} 0 75 0 0 {name=p8 lab=B0}
C {opin.sym} 110 75 0 0 {name=p9 lab=GT}
C {opin.sym} 220 75 0 0 {name=p10 lab=EQ}
C {opin.sym} 330 75 0 0 {name=p11 lab=LT}
C {iopin.sym} 440 75 0 0 {name=p12 lab=VDD}
C {iopin.sym} 550 75 0 0 {name=p13 lab=GND}
C {CMP2.sym} 320 290 0 0 {name=xCMP2_H}
N 110 230 160 230 {lab=A3}
C {lab_pin.sym} 110 230 0 0 {name=l1 lab=A3}
N 110 270 160 270 {lab=A2}
C {lab_pin.sym} 110 270 0 0 {name=l2 lab=A2}
N 110 310 160 310 {lab=B3}
C {lab_pin.sym} 110 310 0 0 {name=l3 lab=B3}
N 110 350 160 350 {lab=B2}
C {lab_pin.sym} 110 350 0 0 {name=l4 lab=B2}
N 480 230 530 230 {lab=GT_H}
C {lab_pin.sym} 530 230 0 1 {name=l5 lab=GT_H}
N 480 290 530 290 {lab=EQ_H}
C {lab_pin.sym} 530 290 0 1 {name=l6 lab=EQ_H}
N 480 350 530 350 {lab=LT_H}
C {lab_pin.sym} 530 350 0 1 {name=l7 lab=LT_H}
N 320 133 320 165 {lab=VDD}
C {lab_pin.sym} 320 133 0 0 {name=l8 lab=VDD}
N 320 415 320 447 {lab=GND}
C {lab_pin.sym} 320 447 0 0 {name=l9 lab=GND}
C {CMP2.sym} 320 745 0 0 {name=xCMP2_L}
N 110 685 160 685 {lab=A1}
C {lab_pin.sym} 110 685 0 0 {name=l10 lab=A1}
N 110 725 160 725 {lab=A0}
C {lab_pin.sym} 110 725 0 0 {name=l11 lab=A0}
N 110 765 160 765 {lab=B1}
C {lab_pin.sym} 110 765 0 0 {name=l12 lab=B1}
N 110 805 160 805 {lab=B0}
C {lab_pin.sym} 110 805 0 0 {name=l13 lab=B0}
N 480 685 530 685 {lab=GT_L}
C {lab_pin.sym} 530 685 0 1 {name=l14 lab=GT_L}
N 480 745 530 745 {lab=EQ_L}
C {lab_pin.sym} 530 745 0 1 {name=l15 lab=EQ_L}
N 480 805 530 805 {lab=LT_L}
C {lab_pin.sym} 530 805 0 1 {name=l16 lab=LT_L}
N 320 588 320 620 {lab=VDD}
C {lab_pin.sym} 320 588 0 0 {name=l17 lab=VDD}
N 320 870 320 902 {lab=GND}
C {lab_pin.sym} 320 902 0 0 {name=l18 lab=GND}
C {AND2_COMPACT.sym} 850 280 0 0 {name=xPG}
N 650 260 700 260 {lab=EQ_H}
C {lab_pin.sym} 650 260 0 0 {name=l19 lab=EQ_H}
N 650 300 700 300 {lab=GT_L}
C {lab_pin.sym} 650 300 0 0 {name=l20 lab=GT_L}
N 1000 280 1050 280 {lab=PG}
C {lab_pin.sym} 1050 280 0 1 {name=l21 lab=PG}
N 850 178 850 210 {lab=VDD}
C {lab_pin.sym} 850 178 0 0 {name=l22 lab=VDD}
N 850 350 850 382 {lab=GND}
C {lab_pin.sym} 850 382 0 0 {name=l23 lab=GND}
C {AND2_COMPACT.sym} 850 540 0 0 {name=xEQ}
N 650 520 700 520 {lab=EQ_H}
C {lab_pin.sym} 650 520 0 0 {name=l24 lab=EQ_H}
N 650 560 700 560 {lab=EQ_L}
C {lab_pin.sym} 650 560 0 0 {name=l25 lab=EQ_L}
N 1000 540 1050 540 {lab=EQ}
C {lab_pin.sym} 1050 540 0 1 {name=l26 lab=EQ}
N 850 438 850 470 {lab=VDD}
C {lab_pin.sym} 850 438 0 0 {name=l27 lab=VDD}
N 850 610 850 642 {lab=GND}
C {lab_pin.sym} 850 642 0 0 {name=l28 lab=GND}
C {AND2_COMPACT.sym} 850 800 0 0 {name=xPL}
N 650 780 700 780 {lab=EQ_H}
C {lab_pin.sym} 650 780 0 0 {name=l29 lab=EQ_H}
N 650 820 700 820 {lab=LT_L}
C {lab_pin.sym} 650 820 0 0 {name=l30 lab=LT_L}
N 1000 800 1050 800 {lab=PL}
C {lab_pin.sym} 1050 800 0 1 {name=l31 lab=PL}
N 850 698 850 730 {lab=VDD}
C {lab_pin.sym} 850 698 0 0 {name=l32 lab=VDD}
N 850 870 850 902 {lab=GND}
C {lab_pin.sym} 850 902 0 0 {name=l33 lab=GND}
C {OR2.sym} 1350 280 0 0 {name=xGT}
N 1180 260 1230 260 {lab=GT_H}
C {lab_pin.sym} 1180 260 0 0 {name=l34 lab=GT_H}
N 1180 300 1230 300 {lab=PG}
C {lab_pin.sym} 1180 300 0 0 {name=l35 lab=PG}
N 1470 280 1520 280 {lab=GT}
C {lab_pin.sym} 1520 280 0 1 {name=l36 lab=GT}
N 1350 148 1350 180 {lab=VDD}
C {lab_pin.sym} 1350 148 0 0 {name=l37 lab=VDD}
N 1350 380 1350 412 {lab=GND}
C {lab_pin.sym} 1350 412 0 0 {name=l38 lab=GND}
C {OR2.sym} 1350 800 0 0 {name=xLT}
N 1180 780 1230 780 {lab=LT_H}
C {lab_pin.sym} 1180 780 0 0 {name=l39 lab=LT_H}
N 1180 820 1230 820 {lab=PL}
C {lab_pin.sym} 1180 820 0 0 {name=l40 lab=PL}
N 1470 800 1520 800 {lab=LT}
C {lab_pin.sym} 1520 800 0 1 {name=l41 lab=LT}
N 1350 668 1350 700 {lab=VDD}
C {lab_pin.sym} 1350 668 0 0 {name=l42 lab=VDD}
N 1350 900 1350 932 {lab=GND}
C {lab_pin.sym} 1350 932 0 0 {name=l43 lab=GND}
