v {xschem version=3.4.8RC file_version=1.3}
G {}
K {}
V {}
S {}
F {}
E {}
T {Medio sumador SKY130A} 0 -200 0 0 0.52 0.52 {}
T {La XOR2 CMOS produce S. La AND2 compacta produce C.} 0 -140 0 0 0.30 0.30 {}
C {ipin.sym} 0 0 0 0 {name=p1 lab=A}
C {ipin.sym} 110 0 0 0 {name=p2 lab=B}
C {opin.sym} 220 0 0 0 {name=p3 lab=S}
C {opin.sym} 330 0 0 0 {name=p4 lab=C}
C {iopin.sym} 440 0 0 0 {name=p5 lab=VDD}
C {iopin.sym} 550 0 0 0 {name=p6 lab=GND}
C {XOR2_CMOS.sym} 370 360 0 0 {name=x_sum}
N 210 340 260 340 {lab=A}
C {lab_pin.sym} 210 340 0 0 {name=l1 lab=A}
N 210 380 260 380 {lab=B}
C {lab_pin.sym} 210 380 0 0 {name=l2 lab=B}
N 370 208 370 240 {lab=VDD}
C {lab_pin.sym} 370 208 0 0 {name=l3 lab=VDD}
N 370 480 370 512 {lab=GND}
C {lab_pin.sym} 370 512 0 0 {name=l4 lab=GND}
N 510 360 560 360 {lab=S}
C {lab_pin.sym} 560 360 0 1 {name=l5 lab=S}
C {AND2_COMPACT.sym} 870 360 0 0 {name=x_carry}
N 670 340 720 340 {lab=A}
C {lab_pin.sym} 670 340 0 0 {name=l6 lab=A}
N 670 380 720 380 {lab=B}
C {lab_pin.sym} 670 380 0 0 {name=l7 lab=B}
N 1020 360 1070 360 {lab=C}
C {lab_pin.sym} 1070 360 0 1 {name=l8 lab=C}
N 870 258 870 290 {lab=VDD}
C {lab_pin.sym} 870 258 0 0 {name=l9 lab=VDD}
N 870 430 870 462 {lab=GND}
C {lab_pin.sym} 870 462 0 0 {name=l10 lab=GND}
