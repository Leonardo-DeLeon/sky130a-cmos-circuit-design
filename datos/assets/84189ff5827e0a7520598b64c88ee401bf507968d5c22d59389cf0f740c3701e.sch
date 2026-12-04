v {xschem version=3.4.8RC file_version=1.2}
G {}
K {}
V {}
S {}
E {}
C {ipin.sym} 380 200 0 0 {name=p1 lab=VIN}
C {opin.sym} 700 320 0 0 {name=p2 lab=VOUT}
C {iopin.sym} 520 530 0 0 {name=p3 lab=GND}
C {iopin.sym} 520 110 0 0 {name=p4 lab=VDD}
C {ipin.sym} 380 430 0 0 {name=p5 lab=VBIAS}
C {sky130_fd_pr/nfet_01v8.sym} 500 200 0 0 {name=M1 W=8 L=0.5 nf=1 mult=1 ad=2.32 as=2.32 pd=16.58 ps=16.58 nrd=0.03625 nrs=0.03625 sa=0 sb=0 sd=0 model=nfet_01v8 spiceprefix=X}
C {sky130_fd_pr/nfet_01v8.sym} 500 430 0 0 {name=M2 W=4 L=1 nf=1 mult=1 ad=1.16 as=1.16 pd=8.58 ps=8.58 nrd=0.0725 nrs=0.0725 sa=0 sb=0 sd=0 model=nfet_01v8 spiceprefix=X}
N 380 200 480 200 {lab=VIN}
N 520 110 520 170 {lab=VDD}
N 520 230 520 320 {lab=VOUT}
N 520 320 520 400 {lab=VOUT}
N 520 320 700 320 {lab=VOUT}
N 380 430 480 430 {lab=VBIAS}
N 520 200 595 200 {lab=GND}
N 595 200 595 290 {lab=GND}
C {lab_pin.sym} 595 290 0 1 {name=l1 lab=GND}
N 520 430 595 430 {lab=GND}
N 595 430 595 490 {lab=GND}
N 520 460 520 490 {lab=GND}
N 520 490 520 530 {lab=GND}
N 520 490 595 490 {lab=GND}
