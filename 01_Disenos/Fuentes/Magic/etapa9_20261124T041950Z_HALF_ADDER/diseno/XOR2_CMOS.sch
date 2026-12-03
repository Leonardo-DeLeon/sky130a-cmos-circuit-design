v {xschem version=3.4.8RC file_version=1.3}
G {}
K {}
V {}
S {}
F {}
E {}
C {ipin.sym} 0 -160 0 0 {name=p0 lab=A}
C {ipin.sym} 120 -160 0 0 {name=p1 lab=B}
C {iopin.sym} 240 -160 0 0 {name=p2 lab=VDD}
C {iopin.sym} 360 -160 0 0 {name=p3 lab=GND}
C {opin.sym} 480 -160 0 0 {name=p4 lab=Y}
T {XOR2 CMOS estatica: 2 inversores + PUN dual del PDN; 6 PMOS / 6 NMOS} 0 -240 0 0 0.3 0.3 {}
T {PDN = A B + AN BN; PUN = (A paralelo B) serie (AN paralelo BN). Etiquetas iguales = nodo comun.} 0 -210 0 0 0.3 0.3 {}
C {sky130_fd_pr/pfet_01v8.sym} -20 0 0 0 {name=M1 W=2 L=0.3 nf=1 mult=1 ad=0.58 as=0.58 pd=4.58 ps=4.58 nrd=0.145 nrs=0.145 sa=0 sb=0 sd=0 model=pfet_01v8 spiceprefix=X}
N 0 -30 0 -70 {lab=VDD}
C {lab_pin.sym} 0 -70 0 0 {name=l1 lab=VDD}
N 0 30 0 70 {lab=AN}
C {lab_pin.sym} 0 70 0 0 {name=l2 lab=AN}
N -40 0 -90 0 {lab=A}
C {lab_pin.sym} -90 0 0 0 {name=l3 lab=A}
N 0 0 70 0 {lab=VDD}
C {lab_pin.sym} 70 0 0 0 {name=l4 lab=VDD}
C {sky130_fd_pr/nfet_01v8.sym} 310 0 0 0 {name=M2 W=1 L=0.3 nf=1 mult=1 ad=0.29 as=0.29 pd=2.58 ps=2.58 nrd=0.29 nrs=0.29 sa=0 sb=0 sd=0 model=nfet_01v8 spiceprefix=X}
N 330 -30 330 -70 {lab=AN}
C {lab_pin.sym} 330 -70 0 0 {name=l5 lab=AN}
N 330 30 330 70 {lab=GND}
C {lab_pin.sym} 330 70 0 0 {name=l6 lab=GND}
N 290 0 240 0 {lab=A}
C {lab_pin.sym} 240 0 0 0 {name=l7 lab=A}
N 330 0 400 0 {lab=GND}
C {lab_pin.sym} 400 0 0 0 {name=l8 lab=GND}
C {sky130_fd_pr/pfet_01v8.sym} 640 0 0 0 {name=M3 W=2 L=0.3 nf=1 mult=1 ad=0.58 as=0.58 pd=4.58 ps=4.58 nrd=0.145 nrs=0.145 sa=0 sb=0 sd=0 model=pfet_01v8 spiceprefix=X}
N 660 -30 660 -70 {lab=VDD}
C {lab_pin.sym} 660 -70 0 0 {name=l9 lab=VDD}
N 660 30 660 70 {lab=BN}
C {lab_pin.sym} 660 70 0 0 {name=l10 lab=BN}
N 620 0 570 0 {lab=B}
C {lab_pin.sym} 570 0 0 0 {name=l11 lab=B}
N 660 0 730 0 {lab=VDD}
C {lab_pin.sym} 730 0 0 0 {name=l12 lab=VDD}
C {sky130_fd_pr/nfet_01v8.sym} 970 0 0 0 {name=M4 W=1 L=0.3 nf=1 mult=1 ad=0.29 as=0.29 pd=2.58 ps=2.58 nrd=0.29 nrs=0.29 sa=0 sb=0 sd=0 model=nfet_01v8 spiceprefix=X}
N 990 -30 990 -70 {lab=BN}
C {lab_pin.sym} 990 -70 0 0 {name=l13 lab=BN}
N 990 30 990 70 {lab=GND}
C {lab_pin.sym} 990 70 0 0 {name=l14 lab=GND}
N 950 0 900 0 {lab=B}
C {lab_pin.sym} 900 0 0 0 {name=l15 lab=B}
N 990 0 1060 0 {lab=GND}
C {lab_pin.sym} 1060 0 0 0 {name=l16 lab=GND}
C {sky130_fd_pr/pfet_01v8.sym} -20 260 0 0 {name=M5 W=4 L=0.3 nf=1 mult=1 ad=1.16 as=1.16 pd=8.58 ps=8.58 nrd=0.0725 nrs=0.0725 sa=0 sb=0 sd=0 model=pfet_01v8 spiceprefix=X}
N 0 230 0 190 {lab=VDD}
C {lab_pin.sym} 0 190 0 0 {name=l17 lab=VDD}
N 0 290 0 330 {lab=P}
C {lab_pin.sym} 0 330 0 0 {name=l18 lab=P}
N -40 260 -90 260 {lab=A}
C {lab_pin.sym} -90 260 0 0 {name=l19 lab=A}
N 0 260 70 260 {lab=VDD}
C {lab_pin.sym} 70 260 0 0 {name=l20 lab=VDD}
C {sky130_fd_pr/pfet_01v8.sym} 310 260 0 0 {name=M6 W=4 L=0.3 nf=1 mult=1 ad=1.16 as=1.16 pd=8.58 ps=8.58 nrd=0.0725 nrs=0.0725 sa=0 sb=0 sd=0 model=pfet_01v8 spiceprefix=X}
N 330 230 330 190 {lab=VDD}
C {lab_pin.sym} 330 190 0 0 {name=l21 lab=VDD}
N 330 290 330 330 {lab=P}
C {lab_pin.sym} 330 330 0 0 {name=l22 lab=P}
N 290 260 240 260 {lab=B}
C {lab_pin.sym} 240 260 0 0 {name=l23 lab=B}
N 330 260 400 260 {lab=VDD}
C {lab_pin.sym} 400 260 0 0 {name=l24 lab=VDD}
C {sky130_fd_pr/pfet_01v8.sym} 640 260 0 0 {name=M7 W=4 L=0.3 nf=1 mult=1 ad=1.16 as=1.16 pd=8.58 ps=8.58 nrd=0.0725 nrs=0.0725 sa=0 sb=0 sd=0 model=pfet_01v8 spiceprefix=X}
N 660 230 660 190 {lab=P}
C {lab_pin.sym} 660 190 0 0 {name=l25 lab=P}
N 660 290 660 330 {lab=Y}
C {lab_pin.sym} 660 330 0 0 {name=l26 lab=Y}
N 620 260 570 260 {lab=AN}
C {lab_pin.sym} 570 260 0 0 {name=l27 lab=AN}
N 660 260 730 260 {lab=VDD}
C {lab_pin.sym} 730 260 0 0 {name=l28 lab=VDD}
C {sky130_fd_pr/pfet_01v8.sym} 970 260 0 0 {name=M8 W=4 L=0.3 nf=1 mult=1 ad=1.16 as=1.16 pd=8.58 ps=8.58 nrd=0.0725 nrs=0.0725 sa=0 sb=0 sd=0 model=pfet_01v8 spiceprefix=X}
N 990 230 990 190 {lab=P}
C {lab_pin.sym} 990 190 0 0 {name=l29 lab=P}
N 990 290 990 330 {lab=Y}
C {lab_pin.sym} 990 330 0 0 {name=l30 lab=Y}
N 950 260 900 260 {lab=BN}
C {lab_pin.sym} 900 260 0 0 {name=l31 lab=BN}
N 990 260 1060 260 {lab=VDD}
C {lab_pin.sym} 1060 260 0 0 {name=l32 lab=VDD}
C {sky130_fd_pr/nfet_01v8.sym} -20 520 0 0 {name=M9 W=2 L=0.3 nf=1 mult=1 ad=0.58 as=0.58 pd=4.58 ps=4.58 nrd=0.145 nrs=0.145 sa=0 sb=0 sd=0 model=nfet_01v8 spiceprefix=X}
N 0 490 0 450 {lab=Y}
C {lab_pin.sym} 0 450 0 0 {name=l33 lab=Y}
N 0 550 0 590 {lab=N}
C {lab_pin.sym} 0 590 0 0 {name=l34 lab=N}
N -40 520 -90 520 {lab=A}
C {lab_pin.sym} -90 520 0 0 {name=l35 lab=A}
N 0 520 70 520 {lab=GND}
C {lab_pin.sym} 70 520 0 0 {name=l36 lab=GND}
C {sky130_fd_pr/nfet_01v8.sym} 310 520 0 0 {name=M10 W=2 L=0.3 nf=1 mult=1 ad=0.58 as=0.58 pd=4.58 ps=4.58 nrd=0.145 nrs=0.145 sa=0 sb=0 sd=0 model=nfet_01v8 spiceprefix=X}
N 330 490 330 450 {lab=N}
C {lab_pin.sym} 330 450 0 0 {name=l37 lab=N}
N 330 550 330 590 {lab=GND}
C {lab_pin.sym} 330 590 0 0 {name=l38 lab=GND}
N 290 520 240 520 {lab=B}
C {lab_pin.sym} 240 520 0 0 {name=l39 lab=B}
N 330 520 400 520 {lab=GND}
C {lab_pin.sym} 400 520 0 0 {name=l40 lab=GND}
C {sky130_fd_pr/nfet_01v8.sym} 640 520 0 0 {name=M11 W=2 L=0.3 nf=1 mult=1 ad=0.58 as=0.58 pd=4.58 ps=4.58 nrd=0.145 nrs=0.145 sa=0 sb=0 sd=0 model=nfet_01v8 spiceprefix=X}
N 660 490 660 450 {lab=Y}
C {lab_pin.sym} 660 450 0 0 {name=l41 lab=Y}
N 660 550 660 590 {lab=M}
C {lab_pin.sym} 660 590 0 0 {name=l42 lab=M}
N 620 520 570 520 {lab=AN}
C {lab_pin.sym} 570 520 0 0 {name=l43 lab=AN}
N 660 520 730 520 {lab=GND}
C {lab_pin.sym} 730 520 0 0 {name=l44 lab=GND}
C {sky130_fd_pr/nfet_01v8.sym} 970 520 0 0 {name=M12 W=2 L=0.3 nf=1 mult=1 ad=0.58 as=0.58 pd=4.58 ps=4.58 nrd=0.145 nrs=0.145 sa=0 sb=0 sd=0 model=nfet_01v8 spiceprefix=X}
N 990 490 990 450 {lab=M}
C {lab_pin.sym} 990 450 0 0 {name=l45 lab=M}
N 990 550 990 590 {lab=GND}
C {lab_pin.sym} 990 590 0 0 {name=l46 lab=GND}
N 950 520 900 520 {lab=BN}
C {lab_pin.sym} 900 520 0 0 {name=l47 lab=BN}
N 990 520 1060 520 {lab=GND}
C {lab_pin.sym} 1060 520 0 0 {name=l48 lab=GND}
