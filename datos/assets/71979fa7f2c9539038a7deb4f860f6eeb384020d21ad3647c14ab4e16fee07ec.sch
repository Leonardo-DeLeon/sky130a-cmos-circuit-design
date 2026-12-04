v {xschem version=3.4.8RC file_version=1.3}
G {}
K {}
V {}
S {}
F {}
E {}
T {Sumador de cuatro bits SKY130A} 0 -200 0 0 0.52 0.52 {}
T {FA0 (LSB) a FA3 (MSB)} 0 -140 0 0 0.30 0.30 {}
C {ipin.sym} 0 0 0 0 {name=p1 lab=A0}
C {ipin.sym} 110 0 0 0 {name=p2 lab=A1}
C {ipin.sym} 220 0 0 0 {name=p3 lab=A2}
C {ipin.sym} 330 0 0 0 {name=p4 lab=A3}
C {ipin.sym} 440 0 0 0 {name=p5 lab=B0}
C {ipin.sym} 550 0 0 0 {name=p6 lab=B1}
C {ipin.sym} 660 0 0 0 {name=p7 lab=B2}
C {ipin.sym} 770 0 0 0 {name=p8 lab=B3}
C {ipin.sym} 0 75 0 0 {name=p9 lab=Cin}
C {opin.sym} 110 75 0 0 {name=p10 lab=S0}
C {opin.sym} 220 75 0 0 {name=p11 lab=S1}
C {opin.sym} 330 75 0 0 {name=p12 lab=S2}
C {opin.sym} 440 75 0 0 {name=p13 lab=S3}
C {opin.sym} 550 75 0 0 {name=p14 lab=Cout}
C {iopin.sym} 660 75 0 0 {name=p15 lab=VDD}
C {iopin.sym} 770 75 0 0 {name=p16 lab=GND}
C {FULL_ADDER.sym} 300 360 0 0 {name=xFA0}
N 110 320 160 320 {lab=A0}
C {lab_pin.sym} 110 320 0 0 {name=l1 lab=A0}
N 110 360 160 360 {lab=B0}
C {lab_pin.sym} 110 360 0 0 {name=l2 lab=B0}
N 110 400 160 400 {lab=Cin}
C {lab_pin.sym} 110 400 0 0 {name=l3 lab=Cin}
N 440 335 490 335 {lab=S0}
C {lab_pin.sym} 490 335 0 1 {name=l4 lab=S0}
N 300 233 300 265 {lab=VDD}
C {lab_pin.sym} 300 233 0 0 {name=l5 lab=VDD}
N 300 455 300 487 {lab=GND}
C {lab_pin.sym} 300 487 0 0 {name=l6 lab=GND}
N 440 385 542 385 {lab=C1}
N 542 385 542 400 {lab=C1}
N 542 400 645 400 {lab=C1}
C {lab_pin.sym} 542 400 0 0 {name=l7 lab=C1}
C {FULL_ADDER.sym} 785 360 0 0 {name=xFA1}
N 595 320 645 320 {lab=A1}
C {lab_pin.sym} 595 320 0 0 {name=l8 lab=A1}
N 595 360 645 360 {lab=B1}
C {lab_pin.sym} 595 360 0 0 {name=l9 lab=B1}
N 925 335 975 335 {lab=S1}
C {lab_pin.sym} 975 335 0 1 {name=l10 lab=S1}
N 785 233 785 265 {lab=VDD}
C {lab_pin.sym} 785 233 0 0 {name=l11 lab=VDD}
N 785 455 785 487 {lab=GND}
C {lab_pin.sym} 785 487 0 0 {name=l12 lab=GND}
N 925 385 1027 385 {lab=C2}
N 1027 385 1027 400 {lab=C2}
N 1027 400 1130 400 {lab=C2}
C {lab_pin.sym} 1027 400 0 0 {name=l13 lab=C2}
C {FULL_ADDER.sym} 1270 360 0 0 {name=xFA2}
N 1080 320 1130 320 {lab=A2}
C {lab_pin.sym} 1080 320 0 0 {name=l14 lab=A2}
N 1080 360 1130 360 {lab=B2}
C {lab_pin.sym} 1080 360 0 0 {name=l15 lab=B2}
N 1410 335 1460 335 {lab=S2}
C {lab_pin.sym} 1460 335 0 1 {name=l16 lab=S2}
N 1270 233 1270 265 {lab=VDD}
C {lab_pin.sym} 1270 233 0 0 {name=l17 lab=VDD}
N 1270 455 1270 487 {lab=GND}
C {lab_pin.sym} 1270 487 0 0 {name=l18 lab=GND}
N 1410 385 1512 385 {lab=C3}
N 1512 385 1512 400 {lab=C3}
N 1512 400 1615 400 {lab=C3}
C {lab_pin.sym} 1512 400 0 0 {name=l19 lab=C3}
C {FULL_ADDER.sym} 1755 360 0 0 {name=xFA3}
N 1565 320 1615 320 {lab=A3}
C {lab_pin.sym} 1565 320 0 0 {name=l20 lab=A3}
N 1565 360 1615 360 {lab=B3}
C {lab_pin.sym} 1565 360 0 0 {name=l21 lab=B3}
N 1895 335 1945 335 {lab=S3}
C {lab_pin.sym} 1945 335 0 1 {name=l22 lab=S3}
N 1895 385 1945 385 {lab=Cout}
C {lab_pin.sym} 1945 385 0 1 {name=l23 lab=Cout}
N 1755 233 1755 265 {lab=VDD}
C {lab_pin.sym} 1755 233 0 0 {name=l24 lab=VDD}
N 1755 455 1755 487 {lab=GND}
C {lab_pin.sym} 1755 487 0 0 {name=l25 lab=GND}
