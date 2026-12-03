v {xschem version=3.4.8RC file_version=1.3}
G {}
K {}
V {}
S {}
F {}
E {}
T {XNOR3 | Y = NOT(A XOR B XOR C) | paridad par} 100 -30 0 0 0.35 0.35 {}
T {T1=XNOR(A,B)   T2=XNOR(T1,C)   Y=NOT(T2)} 100 20 0 0 0.35 0.35 {}
C {XNOR_2ENTRADAS.sym} 250 300 0 0 {name=x1}
C {XNOR_2ENTRADAS.sym} 750 330 0 0 {name=x2}
C {inver.sym} 1300 460 0 0 {name=x3}
C {ipin.sym} 100 270 0 0 {name=pA lab=A}
C {ipin.sym} 100 330 0 0 {name=pB lab=B}
C {ipin.sym} 550 360 0 0 {name=pC lab=C}
C {opin.sym} 1650 330 0 0 {name=pY lab=Y}
C {iopin.sym} 100 100 0 0 {name=pVDD lab=VDD}
C {iopin.sym} 100 550 0 0 {name=pGND lab=GND}
N 100 270 200 270 {lab=A}
N 100 330 200 330 {lab=B}
N 490 300 700 300 {lab=T1}
N 550 360 700 360 {lab=C}
N 990 330 1110 330 {lab=T2}
N 1530 330 1650 330 {lab=Y}
N 100 100 300 100 {lab=VDD}
N 300 100 800 100 {lab=VDD}
N 800 100 1300 100 {lab=VDD}
N 300 100 300 200 {lab=VDD}
N 800 100 800 230 {lab=VDD}
N 1300 100 1300 190 {lab=VDD}
N 100 550 300 550 {lab=GND}
N 300 550 800 550 {lab=GND}
N 800 550 1300 550 {lab=GND}
N 300 400 300 550 {lab=GND}
N 800 430 800 550 {lab=GND}
N 1300 470 1300 550 {lab=GND}
C {lab_pin.sym} 490 300 0 0 {name=l1 lab=T1}
C {lab_pin.sym} 990 330 0 0 {name=l2 lab=T2}
T {x1: XNOR2} 280 440 0 0 0.35 0.35 {}
T {x2: XNOR2} 780 475 0 0 0.35 0.35 {}
T {x3: INV CMOS} 1200 600 0 0 0.35 0.35 {}
