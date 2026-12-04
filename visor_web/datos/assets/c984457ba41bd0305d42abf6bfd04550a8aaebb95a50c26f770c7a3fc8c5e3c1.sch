v {xschem version=3.4.8RC file_version=1.3}
G {}
K {}
V {}
S {}
F {}
E {}
T {Comparador de dos bits SKY130A} 0 -200 0 0 0.52 0.52 {}
T {El bit 0 contribuye a GT o LT cuando E1 está en HIGH.} 0 -140 0 0 0.30 0.30 {}
C {ipin.sym} 0 0 0 0 {name=p1 lab=A1}
C {ipin.sym} 110 0 0 0 {name=p2 lab=A0}
C {ipin.sym} 220 0 0 0 {name=p3 lab=B1}
C {ipin.sym} 330 0 0 0 {name=p4 lab=B0}
C {opin.sym} 440 0 0 0 {name=p5 lab=GT}
C {opin.sym} 550 0 0 0 {name=p6 lab=EQ}
C {opin.sym} 660 0 0 0 {name=p7 lab=LT}
C {iopin.sym} 0 75 0 0 {name=p8 lab=VDD}
C {iopin.sym} 110 75 0 0 {name=p9 lab=GND}
C {CMP1.sym} 270 290 0 0 {name=xMSB}
N 60 260 110 260 {lab=A1}
C {lab_pin.sym} 60 260 0 0 {name=l1 lab=A1}
N 60 320 110 320 {lab=B1}
C {lab_pin.sym} 60 320 0 0 {name=l2 lab=B1}
N 430 230 480 230 {lab=G1}
C {lab_pin.sym} 480 230 0 1 {name=l3 lab=G1}
N 430 290 480 290 {lab=E1}
C {lab_pin.sym} 480 290 0 1 {name=l4 lab=E1}
N 430 350 480 350 {lab=L1}
C {lab_pin.sym} 480 350 0 1 {name=l5 lab=L1}
N 270 133 270 165 {lab=VDD}
C {lab_pin.sym} 270 133 0 0 {name=l6 lab=VDD}
N 270 415 270 447 {lab=GND}
C {lab_pin.sym} 270 447 0 0 {name=l7 lab=GND}
C {CMP1.sym} 270 745 0 0 {name=xLSB}
N 60 715 110 715 {lab=A0}
C {lab_pin.sym} 60 715 0 0 {name=l8 lab=A0}
N 60 775 110 775 {lab=B0}
C {lab_pin.sym} 60 775 0 0 {name=l9 lab=B0}
N 430 685 480 685 {lab=G0}
C {lab_pin.sym} 480 685 0 1 {name=l10 lab=G0}
N 430 745 480 745 {lab=E0}
C {lab_pin.sym} 480 745 0 1 {name=l11 lab=E0}
N 430 805 480 805 {lab=L0}
C {lab_pin.sym} 480 805 0 1 {name=l12 lab=L0}
N 270 588 270 620 {lab=VDD}
C {lab_pin.sym} 270 588 0 0 {name=l13 lab=VDD}
N 270 870 270 902 {lab=GND}
C {lab_pin.sym} 270 902 0 0 {name=l14 lab=GND}
C {AND2_COMPACT.sym} 760 280 0 0 {name=xPG}
N 560 260 610 260 {lab=E1}
C {lab_pin.sym} 560 260 0 0 {name=l15 lab=E1}
N 560 300 610 300 {lab=G0}
C {lab_pin.sym} 560 300 0 0 {name=l16 lab=G0}
N 910 280 960 280 {lab=PG}
C {lab_pin.sym} 960 280 0 1 {name=l17 lab=PG}
N 760 178 760 210 {lab=VDD}
C {lab_pin.sym} 760 178 0 0 {name=l18 lab=VDD}
N 760 350 760 382 {lab=GND}
C {lab_pin.sym} 760 382 0 0 {name=l19 lab=GND}
C {AND2_COMPACT.sym} 760 540 0 0 {name=xEQ}
N 560 520 610 520 {lab=E1}
C {lab_pin.sym} 560 520 0 0 {name=l20 lab=E1}
N 560 560 610 560 {lab=E0}
C {lab_pin.sym} 560 560 0 0 {name=l21 lab=E0}
N 910 540 960 540 {lab=EQ}
C {lab_pin.sym} 960 540 0 1 {name=l22 lab=EQ}
N 760 438 760 470 {lab=VDD}
C {lab_pin.sym} 760 438 0 0 {name=l23 lab=VDD}
N 760 610 760 642 {lab=GND}
C {lab_pin.sym} 760 642 0 0 {name=l24 lab=GND}
C {AND2_COMPACT.sym} 760 800 0 0 {name=xPL}
N 560 780 610 780 {lab=E1}
C {lab_pin.sym} 560 780 0 0 {name=l25 lab=E1}
N 560 820 610 820 {lab=L0}
C {lab_pin.sym} 560 820 0 0 {name=l26 lab=L0}
N 910 800 960 800 {lab=PL}
C {lab_pin.sym} 960 800 0 1 {name=l27 lab=PL}
N 760 698 760 730 {lab=VDD}
C {lab_pin.sym} 760 698 0 0 {name=l28 lab=VDD}
N 760 870 760 902 {lab=GND}
C {lab_pin.sym} 760 902 0 0 {name=l29 lab=GND}
C {OR2.sym} 1220 280 0 0 {name=xGT}
N 1050 260 1100 260 {lab=G1}
C {lab_pin.sym} 1050 260 0 0 {name=l30 lab=G1}
N 1050 300 1100 300 {lab=PG}
C {lab_pin.sym} 1050 300 0 0 {name=l31 lab=PG}
N 1340 280 1390 280 {lab=GT}
C {lab_pin.sym} 1390 280 0 1 {name=l32 lab=GT}
N 1220 148 1220 180 {lab=VDD}
C {lab_pin.sym} 1220 148 0 0 {name=l33 lab=VDD}
N 1220 380 1220 412 {lab=GND}
C {lab_pin.sym} 1220 412 0 0 {name=l34 lab=GND}
C {OR2.sym} 1220 800 0 0 {name=xLT}
N 1050 780 1100 780 {lab=L1}
C {lab_pin.sym} 1050 780 0 0 {name=l35 lab=L1}
N 1050 820 1100 820 {lab=PL}
C {lab_pin.sym} 1050 820 0 0 {name=l36 lab=PL}
N 1340 800 1390 800 {lab=LT}
C {lab_pin.sym} 1390 800 0 1 {name=l37 lab=LT}
N 1220 668 1220 700 {lab=VDD}
C {lab_pin.sym} 1220 668 0 0 {name=l38 lab=VDD}
N 1220 900 1220 932 {lab=GND}
C {lab_pin.sym} 1220 932 0 0 {name=l39 lab=GND}
