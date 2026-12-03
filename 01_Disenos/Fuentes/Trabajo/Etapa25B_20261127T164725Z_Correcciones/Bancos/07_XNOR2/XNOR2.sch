v {xschem version=3.4.8RC file_version=1.3}
G {}
K {}
V {}
S {}
F {}
E {}
T {XNOR2: Y = NOT (A XOR B) | 4 NAND2 + INV} 50 -80 0 0 0.4 0.4 {}
T {Las etiquetas iguales conectan los nodos. VDD=1.8 V en el banco de prueba.} 50 -20 0 0 0.4 0.4 {}
C {NAND.sym} 630 690 0 0 {name=x1}
T {x1: NAND2} 280 140 0 0 0.4 0.4 {}
N 140 360 200 360 {lab=A}
C {lab_pin.sym} 140 360 0 0 {name=l1 sig_type=std_logic lab=A}
N 140 440 200 440 {lab=B}
C {lab_pin.sym} 140 440 0 0 {name=l2 sig_type=std_logic lab=B}
N 370 180 370 220 {lab=VDD}
C {lab_pin.sym} 370 180 0 0 {name=l3 sig_type=std_logic lab=VDD}
N 370 610 370 650 {lab=GND}
C {lab_pin.sym} 370 650 0 0 {name=l4 sig_type=std_logic lab=GND}
N 610 400 670 400 {lab=n1}
C {lab_pin.sym} 670 400 0 1 {name=l5 sig_type=std_logic lab=n1}
C {NAND.sym} 1330 550 0 0 {name=x2}
T {x2: NAND2} 980 0 0 0 0.4 0.4 {}
N 840 220 900 220 {lab=A}
C {lab_pin.sym} 840 220 0 0 {name=l6 sig_type=std_logic lab=A}
N 840 300 900 300 {lab=n1}
C {lab_pin.sym} 840 300 0 0 {name=l7 sig_type=std_logic lab=n1}
N 1070 40 1070 80 {lab=VDD}
C {lab_pin.sym} 1070 40 0 0 {name=l8 sig_type=std_logic lab=VDD}
N 1070 470 1070 510 {lab=GND}
C {lab_pin.sym} 1070 510 0 0 {name=l9 sig_type=std_logic lab=GND}
N 1310 260 1370 260 {lab=n2}
C {lab_pin.sym} 1370 260 0 1 {name=l10 sig_type=std_logic lab=n2}
C {NAND.sym} 1330 1150 0 0 {name=x3}
T {x3: NAND2} 980 600 0 0 0.4 0.4 {}
N 840 820 900 820 {lab=B}
C {lab_pin.sym} 840 820 0 0 {name=l11 sig_type=std_logic lab=B}
N 840 900 900 900 {lab=n1}
C {lab_pin.sym} 840 900 0 0 {name=l12 sig_type=std_logic lab=n1}
N 1070 640 1070 680 {lab=VDD}
C {lab_pin.sym} 1070 640 0 0 {name=l13 sig_type=std_logic lab=VDD}
N 1070 1070 1070 1110 {lab=GND}
C {lab_pin.sym} 1070 1110 0 0 {name=l14 sig_type=std_logic lab=GND}
N 1310 860 1370 860 {lab=n3}
C {lab_pin.sym} 1370 860 0 1 {name=l15 sig_type=std_logic lab=n3}
C {NAND.sym} 2030 690 0 0 {name=x4}
T {x4: NAND2} 1680 140 0 0 0.4 0.4 {}
N 1540 360 1600 360 {lab=n2}
C {lab_pin.sym} 1540 360 0 0 {name=l16 sig_type=std_logic lab=n2}
N 1540 440 1600 440 {lab=n3}
C {lab_pin.sym} 1540 440 0 0 {name=l17 sig_type=std_logic lab=n3}
N 1770 180 1770 220 {lab=VDD}
C {lab_pin.sym} 1770 180 0 0 {name=l18 sig_type=std_logic lab=VDD}
N 1770 610 1770 650 {lab=GND}
C {lab_pin.sym} 1770 650 0 0 {name=l19 sig_type=std_logic lab=GND}
N 2010 400 2070 400 {lab=xor_ab}
C {lab_pin.sym} 2070 400 0 1 {name=l20 sig_type=std_logic lab=xor_ab}
C {inver.sym} 2390 530 0 0 {name=x5}
T {x5: INV} 2310 200 0 0 0.4 0.4 {}
N 2140 400 2200 400 {lab=xor_ab}
C {lab_pin.sym} 2140 400 0 0 {name=l21 sig_type=std_logic lab=xor_ab}
N 2390 220 2390 260 {lab=VDD}
C {lab_pin.sym} 2390 220 0 0 {name=l22 sig_type=std_logic lab=VDD}
N 2390 540 2390 580 {lab=GND}
C {lab_pin.sym} 2390 580 0 0 {name=l23 sig_type=std_logic lab=GND}
N 2620 400 2680 400 {lab=Y}
C {lab_pin.sym} 2680 400 0 1 {name=l24 sig_type=std_logic lab=Y}
C {ipin.sym} 100 800 0 0 {name=p0 lab=A}
C {ipin.sym} 100 860 0 0 {name=p1 lab=B}
C {iopin.sym} 100 920 0 0 {name=p2 lab=VDD}
C {iopin.sym} 100 980 0 0 {name=p3 lab=GND}
C {opin.sym} 100 1040 0 0 {name=p4 lab=Y}
