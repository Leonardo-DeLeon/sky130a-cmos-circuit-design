v {xschem version=3.4.8RC file_version=1.3}
G {}
K {}
V {}
S {}
F {}
E {}
N -280 -60 -270 -60 {lab=A}
N -280 -20 -270 -20 {lab=B}
N -280 20 -270 20 {lab=C}
N -150 -230 130 -230 {lab=VDD}
N 130 -230 420 -230 {lab=VDD}
N 420 -230 420 -140 {lab=VDD}
N -150 230 160 230 {lab=GND}
N 420 140 420 230 {lab=GND}
N 160 230 420 230 {lab=GND}
N 650 0 680 0 {lab=Z}
N -150 150 -150 230 {lab=GND}
N 70 0 230 0 {lab=#net1}
N -150 -230 -150 -150 {lab=VDD}
N -280 60 -270 60 {lab=D}
C {ipin.sym} -280 -20 0 0 {name=B lab=B}
C {ipin.sym} -280 -60 0 0 {name=A lab=A}
C {ipin.sym} -280 20 0 0 {name=C lab=C}
C {iopin.sym} 130 -230 1 1 {name=p1 lab=VDD}
C {iopin.sym} 160 230 3 1 {name=p3 lab=GND}
C {inver.sym} 420 130 0 0 {name=x2}
C {opin.sym} 680 0 0 0 {name=p2 lab=Z}
C {NAND_4ENTRADAS.sym} -90 0 0 0 {name=x1}
C {ipin.sym} -280 60 0 0 {name=D lab=D}
