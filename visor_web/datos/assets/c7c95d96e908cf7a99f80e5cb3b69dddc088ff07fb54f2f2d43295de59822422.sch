v {xschem version=3.4.8RC file_version=1.2}
G {}
K {}
V {}
S {}
E {}
C {ipin.sym} 380 200 0 0 {name=p1 lab=VBIAS}
C {opin.sym} 700 300 0 0 {name=p2 lab=VOUT}
C {iopin.sym} 520 110 0 0 {name=p3 lab=VDD}
C {iopin.sym} 580 370 0 0 {name=p4 lab=GND}
C {sky130_fd_pr/pfet_01v8.sym} 500 200 0 0 {name=M1 W=8 L=2 nf=1 mult=1 ad=4 as=4 pd=17 ps=17 nrd=0.0625 nrs=0.0625 sa=0 sb=0 sd=0 model=pfet_01v8 spiceprefix=X}
N 380 200 480 200 {lab=VBIAS}
N 520 110 520 145 {lab=VDD}
N 520 145 520 170 {lab=VDD}
N 520 145 595 145 {lab=VDD}
N 595 145 595 200 {lab=VDD}
N 520 200 595 200 {lab=VDD}
N 520 230 520 300 {lab=VOUT}
N 520 300 700 300 {lab=VOUT}
T {GND · tap del sustrato físico} 590 354 0 0 0.22 0.22 {}
