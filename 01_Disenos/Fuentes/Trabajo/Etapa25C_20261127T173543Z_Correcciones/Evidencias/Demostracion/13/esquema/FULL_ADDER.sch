v {xschem version=3.4.8RC file_version=1.3}
G {}
K {}
V {}
S {}
F {}
E {}
T {Sumador completo SKY130A} 0 -200 0 0 0.52 0.52 {}
T {HA1 genera S1 y C1. HA2 suma Cin a S1. OR2 combina C1 y C2.} 0 -140 0 0 0.30 0.30 {}
C {ipin.sym} 0 0 0 0 {name=p1 lab=A}
C {ipin.sym} 110 0 0 0 {name=p2 lab=B}
C {ipin.sym} 220 0 0 0 {name=p3 lab=Cin}
C {opin.sym} 330 0 0 0 {name=p4 lab=S}
C {opin.sym} 440 0 0 0 {name=p5 lab=Cout}
C {iopin.sym} 550 0 0 0 {name=p6 lab=VDD}
C {iopin.sym} 660 0 0 0 {name=p7 lab=GND}
C {HALF_ADDER.sym} 300 255 0 0 {name=x_ha1}
N 110 225 160 225 {lab=A}
C {lab_pin.sym} 110 225 0 0 {name=l1 lab=A}
N 110 285 160 285 {lab=B}
C {lab_pin.sym} 110 285 0 0 {name=l2 lab=B}
N 440 225 490 225 {lab=S1}
C {lab_pin.sym} 490 225 0 1 {name=l3 lab=S1}
N 440 285 490 285 {lab=C1}
C {lab_pin.sym} 490 285 0 1 {name=l4 lab=C1}
N 300 128 300 160 {lab=VDD}
C {lab_pin.sym} 300 128 0 0 {name=l5 lab=VDD}
N 300 350 300 382 {lab=GND}
C {lab_pin.sym} 300 382 0 0 {name=l6 lab=GND}
C {HALF_ADDER.sym} 815 255 0 0 {name=x_ha2}
N 625 225 675 225 {lab=S1}
C {lab_pin.sym} 625 225 0 0 {name=l7 lab=S1}
N 625 285 675 285 {lab=Cin}
C {lab_pin.sym} 625 285 0 0 {name=l8 lab=Cin}
N 955 225 1005 225 {lab=S}
C {lab_pin.sym} 1005 225 0 1 {name=l9 lab=S}
N 955 285 1005 285 {lab=C2}
C {lab_pin.sym} 1005 285 0 1 {name=l10 lab=C2}
N 815 128 815 160 {lab=VDD}
C {lab_pin.sym} 815 128 0 0 {name=l11 lab=VDD}
N 815 350 815 382 {lab=GND}
C {lab_pin.sym} 815 382 0 0 {name=l12 lab=GND}
C {OR2.sym} 815 660 0 0 {name=x_or}
N 645 640 695 640 {lab=C1}
C {lab_pin.sym} 645 640 0 0 {name=l13 lab=C1}
N 645 680 695 680 {lab=C2}
C {lab_pin.sym} 645 680 0 0 {name=l14 lab=C2}
N 935 660 985 660 {lab=Cout}
C {lab_pin.sym} 985 660 0 1 {name=l15 lab=Cout}
N 815 528 815 560 {lab=VDD}
C {lab_pin.sym} 815 528 0 0 {name=l16 lab=VDD}
N 815 760 815 792 {lab=GND}
C {lab_pin.sym} 815 792 0 0 {name=l17 lab=GND}
