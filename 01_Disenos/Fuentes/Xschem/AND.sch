v {xschem version=3.4.8RC file_version=1.3}
G {}
K {}
V {}
S {}
F {}
E {}
N 500 0 530 0 {lab=Z}
N -130 0 80 0 {lab=#net1}
N -560 -40 -540 -40 {lab=A}
N -560 40 -540 40 {lab=B}
N -40 -240 270 -240 {lab=VDD}
N -370 -240 -40 -240 {lab=VDD}
N -370 -240 -370 -180 {lab=VDD}
N 270 -240 270 -140 {lab=VDD}
N -370 260 -10 260 {lab=GND}
N -370 210 -370 260 {lab=GND}
N -10 260 270 260 {lab=GND}
N 270 140 270 260 {lab=GND}
C {inver.sym} 270 130 0 0 {name=x1}
C {opin.sym} 530 0 0 0 {name=Z lab=Z}
C {NAND.sym} -110 290 0 0 {name=x2}
C {ipin.sym} -560 -40 0 0 {name=p1 lab=A}
C {ipin.sym} -560 40 0 0 {name=p3 lab=B}
C {ipin.sym} -40 -240 1 0 {name=p2 lab=VDD}
C {ipin.sym} -10 260 3 0 {name=p4 lab=GND}
