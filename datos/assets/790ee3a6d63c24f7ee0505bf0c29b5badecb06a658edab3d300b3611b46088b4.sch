v {xschem version=3.4.8RC file_version=1.2}
G {}
K {}
V {}
S {}
E {}
T {Núcleo NMOS · Resistencia de carga externa} 245 55 0 0 0.42 0.42 {}
N 380 430 480 430 {lab=VIN}
C {ipin.sym} 380 430 0 0 {name=p1 lab=VIN}
N 520 355 700 355 {lab=VOUT}
C {opin.sym} 700 355 0 0 {name=p2 lab=VOUT}
N 520 355 520 400 {lab=VOUT}
N 520 430 585 430 {lab=GND}
N 585 430 585 490 {lab=GND}
N 520 460 520 530 {lab=GND}
N 520 490 585 490 {lab=GND}
C {iopin.sym} 520 530 0 0 {name=p3 lab=GND}
C {sky130_fd_pr/nfet_01v8.sym} 500 430 0 0 {name=M1 W=10 L=1 nf=1 mult=1 ad=2.9 as=2.9 pd=20.58 ps=20.58 nrd=0.028999999999999998 nrs=0.028999999999999998 sa=0 sb=0 sd=0 model=nfet_01v8 spiceprefix=X}
