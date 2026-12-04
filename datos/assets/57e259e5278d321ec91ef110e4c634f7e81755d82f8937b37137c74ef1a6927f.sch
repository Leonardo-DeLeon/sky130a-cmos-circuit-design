v {xschem version=3.4.8RC file_version=1.3}
G {}
K {}
V {}
S {}
F {}
E {}
T {Predecodificador A B} 0 -110 0 0 0.6 0.6 {}
T {P0, P1, P2, P3 representan AB = 00, 01, 10, 11.} 0 -50 0 0 0.32 0.32 {}
C {ipin.sym} 0 0 0 0 {name=p1 lab=A}
C {ipin.sym} 120 0 0 0 {name=p2 lab=B}
C {opin.sym} 0 200 0 0 {name=p3 lab=P0}
C {opin.sym} 120 200 0 0 {name=p4 lab=P1}
C {opin.sym} 240 200 0 0 {name=p5 lab=P2}
C {opin.sym} 360 200 0 0 {name=p6 lab=P3}
C {iopin.sym} 0 380 0 0 {name=p7 lab=VDD}
C {iopin.sym} 120 380 0 0 {name=p8 lab=GND}
C {inver.sym} 240 790 0 0 {name=x_inv_a}
N 5 660 50 660 {lab=A}
C {lab_pin.sym} 5 660 0 0 {name=l1 lab=A}
N 240 485 240 520 {lab=VDD}
C {lab_pin.sym} 240 485 0 0 {name=l2 lab=VDD}
N 240 800 240 835 {lab=GND}
C {lab_pin.sym} 240 835 0 0 {name=l3 lab=GND}
N 470 660 515 660 {lab=AN}
C {lab_pin.sym} 515 660 0 1 {name=l4 lab=AN}
C {inver.sym} 240 1160 0 0 {name=x_inv_b}
N 5 1030 50 1030 {lab=B}
C {lab_pin.sym} 5 1030 0 0 {name=l5 lab=B}
N 240 855 240 890 {lab=VDD}
C {lab_pin.sym} 240 855 0 0 {name=l6 lab=VDD}
N 240 1170 240 1205 {lab=GND}
C {lab_pin.sym} 240 1205 0 0 {name=l7 lab=GND}
N 470 1030 515 1030 {lab=BN}
C {lab_pin.sym} 515 1030 0 1 {name=l8 lab=BN}
C {AND2_COMPACT.sym} 710 660 0 0 {name=x_p0}
N 515 640 560 640 {lab=AN}
C {lab_pin.sym} 515 640 0 0 {name=l9 lab=AN}
N 515 680 560 680 {lab=BN}
C {lab_pin.sym} 515 680 0 0 {name=l10 lab=BN}
N 860 660 905 660 {lab=P0}
C {lab_pin.sym} 905 660 0 1 {name=l11 lab=P0}
N 710 555 710 590 {lab=VDD}
C {lab_pin.sym} 710 555 0 0 {name=l12 lab=VDD}
N 710 730 710 765 {lab=GND}
C {lab_pin.sym} 710 765 0 0 {name=l13 lab=GND}
C {AND2_COMPACT.sym} 1200 660 0 0 {name=x_p1}
N 1005 640 1050 640 {lab=AN}
C {lab_pin.sym} 1005 640 0 0 {name=l14 lab=AN}
N 1005 680 1050 680 {lab=B}
C {lab_pin.sym} 1005 680 0 0 {name=l15 lab=B}
N 1350 660 1395 660 {lab=P1}
C {lab_pin.sym} 1395 660 0 1 {name=l16 lab=P1}
N 1200 555 1200 590 {lab=VDD}
C {lab_pin.sym} 1200 555 0 0 {name=l17 lab=VDD}
N 1200 730 1200 765 {lab=GND}
C {lab_pin.sym} 1200 765 0 0 {name=l18 lab=GND}
C {AND2_COMPACT.sym} 710 1000 0 0 {name=x_p2}
N 515 980 560 980 {lab=A}
C {lab_pin.sym} 515 980 0 0 {name=l19 lab=A}
N 515 1020 560 1020 {lab=BN}
C {lab_pin.sym} 515 1020 0 0 {name=l20 lab=BN}
N 860 1000 905 1000 {lab=P2}
C {lab_pin.sym} 905 1000 0 1 {name=l21 lab=P2}
N 710 895 710 930 {lab=VDD}
C {lab_pin.sym} 710 895 0 0 {name=l22 lab=VDD}
N 710 1070 710 1105 {lab=GND}
C {lab_pin.sym} 710 1105 0 0 {name=l23 lab=GND}
C {AND2_COMPACT.sym} 1200 1000 0 0 {name=x_p3}
N 1005 980 1050 980 {lab=A}
C {lab_pin.sym} 1005 980 0 0 {name=l24 lab=A}
N 1005 1020 1050 1020 {lab=B}
C {lab_pin.sym} 1005 1020 0 0 {name=l25 lab=B}
N 1350 1000 1395 1000 {lab=P3}
C {lab_pin.sym} 1395 1000 0 1 {name=l26 lab=P3}
N 1200 895 1200 930 {lab=VDD}
C {lab_pin.sym} 1200 895 0 0 {name=l27 lab=VDD}
N 1200 1070 1200 1105 {lab=GND}
C {lab_pin.sym} 1200 1105 0 0 {name=l28 lab=GND}
