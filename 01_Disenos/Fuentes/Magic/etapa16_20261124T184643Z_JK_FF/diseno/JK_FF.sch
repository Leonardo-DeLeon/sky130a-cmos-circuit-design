v {xschem version=3.4.8RC file_version=1.3}
G {}
K {}
V {}
S {}
F {}
E {}
T {Flip-Flop JK por flanco ascendente} 0 -145 0 0 0.48 0.48 {}
C {ipin.sym} 20 -60 0 0 {name=p1 lab=J}
C {ipin.sym} 150 -60 0 0 {name=p2 lab=K}
C {ipin.sym} 280 -60 0 0 {name=p3 lab=CLK}
C {opin.sym} 410 -60 0 0 {name=p4 lab=Q}
C {opin.sym} 540 -60 0 0 {name=p5 lab=Qbar}
C {iopin.sym} 670 -60 0 0 {name=p6 lab=VDD}
C {iopin.sym} 800 -60 0 0 {name=p7 lab=GND}
T {D_JK = (J AND Qbar) OR ((NOT K) AND Q)} 20 30 0 0 0.28 0.28 {}
C {inver.sym} 220 450 0 0 {name=xNotK}
N 50 450 100 450 {lab=K}
C {lab_pin.sym} 50 450 0 0 {name=l1 lab=K}
N 220 310 220 350 {lab=VDD}
C {lab_pin.sym} 220 310 0 0 {name=l2 lab=VDD}
N 220 550 220 590 {lab=GND}
C {lab_pin.sym} 220 590 0 0 {name=l3 lab=GND}
N 340 450 390 450 {lab=KB}
C {lab_pin.sym} 390 450 0 1 {name=l4 lab=KB}
C {AND2_COMPACT.sym} 640 215 0 0 {name=xSetTerm}
N 440 195 490 195 {lab=J}
C {lab_pin.sym} 440 195 0 0 {name=l5 lab=J}
N 440 235 490 235 {lab=Qbar}
C {lab_pin.sym} 440 235 0 0 {name=l6 lab=Qbar}
N 790 215 840 215 {lab=J_Qbar}
C {lab_pin.sym} 840 215 0 1 {name=l7 lab=J_Qbar}
N 640 105 640 145 {lab=VDD}
C {lab_pin.sym} 640 105 0 0 {name=l8 lab=VDD}
N 640 285 640 325 {lab=GND}
C {lab_pin.sym} 640 325 0 0 {name=l9 lab=GND}
C {AND2_COMPACT.sym} 640 450 0 0 {name=xHoldTerm}
N 440 430 490 430 {lab=KB}
C {lab_pin.sym} 440 430 0 0 {name=l10 lab=KB}
N 440 470 490 470 {lab=Q}
C {lab_pin.sym} 440 470 0 0 {name=l11 lab=Q}
N 790 450 840 450 {lab=KB_Q}
C {lab_pin.sym} 840 450 0 1 {name=l12 lab=KB_Q}
N 640 340 640 380 {lab=VDD}
C {lab_pin.sym} 640 340 0 0 {name=l13 lab=VDD}
N 640 520 640 560 {lab=GND}
C {lab_pin.sym} 640 560 0 0 {name=l14 lab=GND}
C {OR2.sym} 1120 325 0 0 {name=xNext}
N 950 305 1000 305 {lab=J_Qbar}
C {lab_pin.sym} 950 305 0 0 {name=l15 lab=J_Qbar}
N 950 345 1000 345 {lab=KB_Q}
C {lab_pin.sym} 950 345 0 0 {name=l16 lab=KB_Q}
N 1240 325 1290 325 {lab=D_JK}
C {lab_pin.sym} 1290 325 0 1 {name=l17 lab=D_JK}
N 1120 185 1120 225 {lab=VDD}
C {lab_pin.sym} 1120 185 0 0 {name=l18 lab=VDD}
N 1120 425 1120 465 {lab=GND}
C {lab_pin.sym} 1120 465 0 0 {name=l19 lab=GND}
C {DFF_MS.sym} 1580 345 0 0 {name=xState}
N 1410 325 1460 325 {lab=D_JK}
C {lab_pin.sym} 1410 325 0 0 {name=l20 lab=D_JK}
N 1410 365 1460 365 {lab=CLK}
C {lab_pin.sym} 1410 365 0 0 {name=l21 lab=CLK}
N 1700 325 1750 325 {lab=Q}
C {lab_pin.sym} 1750 325 0 1 {name=l22 lab=Q}
N 1700 365 1750 365 {lab=Qbar}
C {lab_pin.sym} 1750 365 0 1 {name=l23 lab=Qbar}
N 1580 205 1580 245 {lab=VDD}
C {lab_pin.sym} 1580 205 0 0 {name=l24 lab=VDD}
N 1580 445 1580 485 {lab=GND}
C {lab_pin.sym} 1580 485 0 0 {name=l25 lab=GND}
