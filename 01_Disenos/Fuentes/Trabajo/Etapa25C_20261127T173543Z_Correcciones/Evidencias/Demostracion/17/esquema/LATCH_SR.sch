v {xschem version=3.4.8RC file_version=1.3}
G {}
K {}
V {}
S {}
F {}
E {}
T {Latch SR CMOS asíncrono} 80 -50 0 0 0.45 0.45 {}
T {SET y RESET activos en HIGH} 80 5 0 0 0.26 0.26 {}
T {Q = NOT(R OR Qbar)} 590 100 0 0 0.26 0.26 {}
T {Qbar = NOT(S OR Q)} 590 425 0 0 0.26 0.26 {}
C {ipin.sym} 80 480 0 0 {name=p1 lab=S}
C {ipin.sym} 80 160 0 0 {name=p2 lab=R}
C {opin.sym} 780 180 0 0 {name=p3 lab=Q}
C {opin.sym} 780 500 0 0 {name=p4 lab=Qbar}
C {iopin.sym} 80 620 0 0 {name=p5 lab=VDD}
C {iopin.sym} 80 670 0 0 {name=p6 lab=GND}
C {NOR2_COMPACT.sym} 450 180 0 0 {name=xQ}
C {NOR2_COMPACT.sym} 450 500 0 0 {name=xQbar}
N 80 160 330 160 {lab=R}
N 80 480 330 480 {lab=S}
N 570 180 700 180 {lab=Q}
N 700 180 780 180 {lab=Q}
N 700 180 700 365 {lab=Q}
N 245 365 700 365 {lab=Q}
N 245 365 245 520 {lab=Q}
N 245 520 330 520 {lab=Q}
N 570 500 650 500 {lab=Qbar}
N 650 500 780 500 {lab=Qbar}
N 650 300 650 500 {lab=Qbar}
N 170 300 650 300 {lab=Qbar}
N 170 200 170 300 {lab=Qbar}
N 170 200 330 200 {lab=Qbar}
N 450 55 450 80 {lab=VDD}
N 450 280 450 292 {lab=GND}
N 450 385 450 400 {lab=VDD}
N 450 600 450 625 {lab=GND}
C {lab_pin.sym} 450 55 0 0 {name=l1 lab=VDD}
C {lab_pin.sym} 450 292 0 0 {name=l2 lab=GND}
C {lab_pin.sym} 450 385 0 0 {name=l3 lab=VDD}
C {lab_pin.sym} 450 625 0 0 {name=l4 lab=GND}
