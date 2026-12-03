v {xschem version=3.4.8RC file_version=1.3}
G {}
K {}
V {}
S {}
F {}
E {}
T {MUX2:1 · selección por S} -140 -135 0 0 0.55 0.55 {}
T {Y = D0 cuando S=0 y D1 cuando S=1. Conexiones por etiquetas.} -140 -82 0 0 0.31 0.31 {}
C {ipin.sym} -70 125 0 0 {name=p1 lab=D0}
C {ipin.sym} -70 170 0 0 {name=p2 lab=D1}
C {ipin.sym} -70 215 0 0 {name=p3 lab=S}
C {opin.sym} -70 260 0 0 {name=p4 lab=Y}
C {iopin.sym} -70 305 0 0 {name=p5 lab=VDD}
C {iopin.sym} -70 350 0 0 {name=p6 lab=GND}
C {inver.sym} 380 420 0 0 {name=x_inv}
N 145 290 190 290 {lab=S}
C {lab_pin.sym} 145 290 0 0 {name=l1 lab=S}
N 380 120 380 150 {lab=VDD}
C {lab_pin.sym} 380 120 0 0 {name=l2 lab=VDD}
N 380 430 380 460 {lab=GND}
C {lab_pin.sym} 380 460 0 0 {name=l3 lab=GND}
N 610 290 655 290 {lab=SN}
C {lab_pin.sym} 655 290 0 1 {name=l4 lab=SN}
C {NAND.sym} 1250 515 0 0 {name=x_lo}
N 775 185 820 185 {lab=D0}
C {lab_pin.sym} 775 185 0 0 {name=l5 lab=D0}
N 775 265 820 265 {lab=SN}
C {lab_pin.sym} 775 265 0 0 {name=l6 lab=SN}
N 945 45 990 45 {lab=VDD}
C {lab_pin.sym} 945 45 0 0 {name=l7 lab=VDD}
N 945 435 990 435 {lab=GND}
C {lab_pin.sym} 945 435 0 0 {name=l8 lab=GND}
N 1185 225 1230 225 {lab=N0}
C {lab_pin.sym} 1185 225 0 0 {name=l9 lab=N0}
C {NAND.sym} 1250 1100 0 0 {name=x_hi}
N 775 770 820 770 {lab=D1}
C {lab_pin.sym} 775 770 0 0 {name=l10 lab=D1}
N 775 850 820 850 {lab=S}
C {lab_pin.sym} 775 850 0 0 {name=l11 lab=S}
N 945 630 990 630 {lab=VDD}
C {lab_pin.sym} 945 630 0 0 {name=l12 lab=VDD}
N 945 1020 990 1020 {lab=GND}
C {lab_pin.sym} 945 1020 0 0 {name=l13 lab=GND}
N 1185 810 1230 810 {lab=N1}
C {lab_pin.sym} 1185 810 0 0 {name=l14 lab=N1}
C {NAND.sym} 1900 750 0 0 {name=x_y}
N 1425 420 1470 420 {lab=N0}
C {lab_pin.sym} 1425 420 0 0 {name=l15 lab=N0}
N 1425 500 1470 500 {lab=N1}
C {lab_pin.sym} 1425 500 0 0 {name=l16 lab=N1}
N 1595 280 1640 280 {lab=VDD}
C {lab_pin.sym} 1595 280 0 0 {name=l17 lab=VDD}
N 1595 670 1640 670 {lab=GND}
C {lab_pin.sym} 1595 670 0 0 {name=l18 lab=GND}
N 1835 460 1880 460 {lab=Y}
C {lab_pin.sym} 1835 460 0 0 {name=l19 lab=Y}
