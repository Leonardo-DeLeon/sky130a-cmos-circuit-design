v {xschem version=3.4.8RC file_version=1.3}
G {}
K {}
V {}
S {}
F {}
E {}
T {Decodificador 3 a 8} 0 -110 0 0 0.6 0.6 {}
T {ABC selecciona Y[4 A + 2 B + C]. Salidas activas en alto.} 0 -50 0 0 0.32 0.32 {}
C {ipin.sym} 0 0 0 0 {name=p1 lab=A}
C {ipin.sym} 120 0 0 0 {name=p2 lab=B}
C {ipin.sym} 240 0 0 0 {name=p3 lab=C}
C {opin.sym} 0 200 0 0 {name=p4 lab=Y0}
C {opin.sym} 120 200 0 0 {name=p5 lab=Y1}
C {opin.sym} 240 200 0 0 {name=p6 lab=Y2}
C {opin.sym} 360 200 0 0 {name=p7 lab=Y3}
C {opin.sym} 480 200 0 0 {name=p8 lab=Y4}
C {opin.sym} 600 200 0 0 {name=p9 lab=Y5}
C {opin.sym} 720 200 0 0 {name=p10 lab=Y6}
C {opin.sym} 840 200 0 0 {name=p11 lab=Y7}
C {iopin.sym} 0 380 0 0 {name=p12 lab=VDD}
C {iopin.sym} 120 380 0 0 {name=p13 lab=GND}
C {PREDEC_AB.sym} 260 650 0 0 {name=x_ab}
N 65 630 110 630 {lab=A}
C {lab_pin.sym} 65 630 0 0 {name=l1 lab=A}
N 65 670 110 670 {lab=B}
C {lab_pin.sym} 65 670 0 0 {name=l2 lab=B}
N 410 590 455 590 {lab=P0}
C {lab_pin.sym} 455 590 0 1 {name=l3 lab=P0}
N 410 630 455 630 {lab=P1}
C {lab_pin.sym} 455 630 0 1 {name=l4 lab=P1}
N 410 670 455 670 {lab=P2}
C {lab_pin.sym} 455 670 0 1 {name=l5 lab=P2}
N 410 710 455 710 {lab=P3}
C {lab_pin.sym} 455 710 0 1 {name=l6 lab=P3}
N 260 505 260 540 {lab=VDD}
C {lab_pin.sym} 260 505 0 0 {name=l7 lab=VDD}
N 260 760 260 795 {lab=GND}
C {lab_pin.sym} 260 795 0 0 {name=l8 lab=GND}
C {inver.sym} 235 1120 0 0 {name=x_inv_c}
N 0 990 45 990 {lab=C}
C {lab_pin.sym} 0 990 0 0 {name=l9 lab=C}
N 235 815 235 850 {lab=VDD}
C {lab_pin.sym} 235 815 0 0 {name=l10 lab=VDD}
N 235 1130 235 1165 {lab=GND}
C {lab_pin.sym} 235 1165 0 0 {name=l11 lab=GND}
N 465 990 510 990 {lab=CN}
C {lab_pin.sym} 510 990 0 1 {name=l12 lab=CN}
C {AND2_COMPACT.sym} 795 600 0 0 {name=x_y0}
N 600 580 645 580 {lab=P0}
C {lab_pin.sym} 600 580 0 0 {name=l13 lab=P0}
N 600 620 645 620 {lab=CN}
C {lab_pin.sym} 600 620 0 0 {name=l14 lab=CN}
N 945 600 990 600 {lab=Y0}
C {lab_pin.sym} 990 600 0 1 {name=l15 lab=Y0}
N 795 495 795 530 {lab=VDD}
C {lab_pin.sym} 795 495 0 0 {name=l16 lab=VDD}
N 795 670 795 705 {lab=GND}
C {lab_pin.sym} 795 705 0 0 {name=l17 lab=GND}
C {AND2_COMPACT.sym} 1300 600 0 0 {name=x_y1}
N 1105 580 1150 580 {lab=P0}
C {lab_pin.sym} 1105 580 0 0 {name=l18 lab=P0}
N 1105 620 1150 620 {lab=C}
C {lab_pin.sym} 1105 620 0 0 {name=l19 lab=C}
N 1450 600 1495 600 {lab=Y1}
C {lab_pin.sym} 1495 600 0 1 {name=l20 lab=Y1}
N 1300 495 1300 530 {lab=VDD}
C {lab_pin.sym} 1300 495 0 0 {name=l21 lab=VDD}
N 1300 670 1300 705 {lab=GND}
C {lab_pin.sym} 1300 705 0 0 {name=l22 lab=GND}
C {AND2_COMPACT.sym} 795 820 0 0 {name=x_y2}
N 600 800 645 800 {lab=P1}
C {lab_pin.sym} 600 800 0 0 {name=l23 lab=P1}
N 600 840 645 840 {lab=CN}
C {lab_pin.sym} 600 840 0 0 {name=l24 lab=CN}
N 945 820 990 820 {lab=Y2}
C {lab_pin.sym} 990 820 0 1 {name=l25 lab=Y2}
N 795 715 795 750 {lab=VDD}
C {lab_pin.sym} 795 715 0 0 {name=l26 lab=VDD}
N 795 890 795 925 {lab=GND}
C {lab_pin.sym} 795 925 0 0 {name=l27 lab=GND}
C {AND2_COMPACT.sym} 1300 820 0 0 {name=x_y3}
N 1105 800 1150 800 {lab=P1}
C {lab_pin.sym} 1105 800 0 0 {name=l28 lab=P1}
N 1105 840 1150 840 {lab=C}
C {lab_pin.sym} 1105 840 0 0 {name=l29 lab=C}
N 1450 820 1495 820 {lab=Y3}
C {lab_pin.sym} 1495 820 0 1 {name=l30 lab=Y3}
N 1300 715 1300 750 {lab=VDD}
C {lab_pin.sym} 1300 715 0 0 {name=l31 lab=VDD}
N 1300 890 1300 925 {lab=GND}
C {lab_pin.sym} 1300 925 0 0 {name=l32 lab=GND}
C {AND2_COMPACT.sym} 795 1040 0 0 {name=x_y4}
N 600 1020 645 1020 {lab=P2}
C {lab_pin.sym} 600 1020 0 0 {name=l33 lab=P2}
N 600 1060 645 1060 {lab=CN}
C {lab_pin.sym} 600 1060 0 0 {name=l34 lab=CN}
N 945 1040 990 1040 {lab=Y4}
C {lab_pin.sym} 990 1040 0 1 {name=l35 lab=Y4}
N 795 935 795 970 {lab=VDD}
C {lab_pin.sym} 795 935 0 0 {name=l36 lab=VDD}
N 795 1110 795 1145 {lab=GND}
C {lab_pin.sym} 795 1145 0 0 {name=l37 lab=GND}
C {AND2_COMPACT.sym} 1300 1040 0 0 {name=x_y5}
N 1105 1020 1150 1020 {lab=P2}
C {lab_pin.sym} 1105 1020 0 0 {name=l38 lab=P2}
N 1105 1060 1150 1060 {lab=C}
C {lab_pin.sym} 1105 1060 0 0 {name=l39 lab=C}
N 1450 1040 1495 1040 {lab=Y5}
C {lab_pin.sym} 1495 1040 0 1 {name=l40 lab=Y5}
N 1300 935 1300 970 {lab=VDD}
C {lab_pin.sym} 1300 935 0 0 {name=l41 lab=VDD}
N 1300 1110 1300 1145 {lab=GND}
C {lab_pin.sym} 1300 1145 0 0 {name=l42 lab=GND}
C {AND2_COMPACT.sym} 795 1260 0 0 {name=x_y6}
N 600 1240 645 1240 {lab=P3}
C {lab_pin.sym} 600 1240 0 0 {name=l43 lab=P3}
N 600 1280 645 1280 {lab=CN}
C {lab_pin.sym} 600 1280 0 0 {name=l44 lab=CN}
N 945 1260 990 1260 {lab=Y6}
C {lab_pin.sym} 990 1260 0 1 {name=l45 lab=Y6}
N 795 1155 795 1190 {lab=VDD}
C {lab_pin.sym} 795 1155 0 0 {name=l46 lab=VDD}
N 795 1330 795 1365 {lab=GND}
C {lab_pin.sym} 795 1365 0 0 {name=l47 lab=GND}
C {AND2_COMPACT.sym} 1300 1260 0 0 {name=x_y7}
N 1105 1240 1150 1240 {lab=P3}
C {lab_pin.sym} 1105 1240 0 0 {name=l48 lab=P3}
N 1105 1280 1150 1280 {lab=C}
C {lab_pin.sym} 1105 1280 0 0 {name=l49 lab=C}
N 1450 1260 1495 1260 {lab=Y7}
C {lab_pin.sym} 1495 1260 0 1 {name=l50 lab=Y7}
N 1300 1155 1300 1190 {lab=VDD}
C {lab_pin.sym} 1300 1155 0 0 {name=l51 lab=VDD}
N 1300 1330 1300 1365 {lab=GND}
C {lab_pin.sym} 1300 1365 0 0 {name=l52 lab=GND}
