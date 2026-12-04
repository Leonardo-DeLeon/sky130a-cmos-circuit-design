v {xschem version=3.4.8RC file_version=1.3}
G {}
K {}
V {}
S {}
F {}
E {}
T {Flip-Flop D maestro-esclavo por flanco ascendente} 0 -145 0 0 0.48 0.48 {}
C {ipin.sym} 20 -60 0 0 {name=p1 lab=D}
C {ipin.sym} 150 -60 0 0 {name=p2 lab=CLK}
C {opin.sym} 280 -60 0 0 {name=p3 lab=Q}
C {opin.sym} 410 -60 0 0 {name=p4 lab=Qbar}
C {iopin.sym} 540 -60 0 0 {name=p5 lab=VDD}
C {iopin.sym} 670 -60 0 0 {name=p6 lab=GND}
T {Dos fases sin solape mediante CLK y una réplica retardada DLY6.} 20 45 0 0 0.28 0.28 {}
C {inver.sym} 220 230 0 0 {name=xClock1}
N 50 230 100 230 {lab=CLK}
C {lab_pin.sym} 50 230 0 0 {name=l1 lab=CLK}
N 220 90 220 130 {lab=VDD}
C {lab_pin.sym} 220 90 0 0 {name=l2 lab=VDD}
N 220 330 220 370 {lab=GND}
C {lab_pin.sym} 220 370 0 0 {name=l3 lab=GND}
N 340 230 390 230 {lab=DLY1}
C {lab_pin.sym} 390 230 0 1 {name=l4 lab=DLY1}
C {inver.sym} 650 230 0 0 {name=xClock2}
N 480 230 530 230 {lab=DLY1}
C {lab_pin.sym} 480 230 0 0 {name=l5 lab=DLY1}
N 650 90 650 130 {lab=VDD}
C {lab_pin.sym} 650 90 0 0 {name=l6 lab=VDD}
N 650 330 650 370 {lab=GND}
C {lab_pin.sym} 650 370 0 0 {name=l7 lab=GND}
N 770 230 820 230 {lab=DLY2}
C {lab_pin.sym} 820 230 0 1 {name=l8 lab=DLY2}
C {inver.sym} 1080 230 0 0 {name=xClock3}
N 910 230 960 230 {lab=DLY2}
C {lab_pin.sym} 910 230 0 0 {name=l9 lab=DLY2}
N 1080 90 1080 130 {lab=VDD}
C {lab_pin.sym} 1080 90 0 0 {name=l10 lab=VDD}
N 1080 330 1080 370 {lab=GND}
C {lab_pin.sym} 1080 370 0 0 {name=l11 lab=GND}
N 1200 230 1250 230 {lab=DLY3}
C {lab_pin.sym} 1250 230 0 1 {name=l12 lab=DLY3}
C {inver.sym} 220 570 0 0 {name=xClock4}
N 50 570 100 570 {lab=DLY3}
C {lab_pin.sym} 50 570 0 0 {name=l13 lab=DLY3}
N 220 430 220 470 {lab=VDD}
C {lab_pin.sym} 220 430 0 0 {name=l14 lab=VDD}
N 220 670 220 710 {lab=GND}
C {lab_pin.sym} 220 710 0 0 {name=l15 lab=GND}
N 340 570 390 570 {lab=DLY4}
C {lab_pin.sym} 390 570 0 1 {name=l16 lab=DLY4}
C {inver.sym} 650 570 0 0 {name=xClock5}
N 480 570 530 570 {lab=DLY4}
C {lab_pin.sym} 480 570 0 0 {name=l17 lab=DLY4}
N 650 430 650 470 {lab=VDD}
C {lab_pin.sym} 650 430 0 0 {name=l18 lab=VDD}
N 650 670 650 710 {lab=GND}
C {lab_pin.sym} 650 710 0 0 {name=l19 lab=GND}
N 770 570 820 570 {lab=DLY5}
C {lab_pin.sym} 820 570 0 1 {name=l20 lab=DLY5}
C {inver.sym} 1080 570 0 0 {name=xClock6}
N 910 570 960 570 {lab=DLY5}
C {lab_pin.sym} 910 570 0 0 {name=l21 lab=DLY5}
N 1080 430 1080 470 {lab=VDD}
C {lab_pin.sym} 1080 430 0 0 {name=l22 lab=VDD}
N 1080 670 1080 710 {lab=GND}
C {lab_pin.sym} 1080 710 0 0 {name=l23 lab=GND}
N 1200 570 1250 570 {lab=DLY6}
C {lab_pin.sym} 1250 570 0 1 {name=l24 lab=DLY6}
C {NOR2_COMPACT.sym} 220 925 0 0 {name=xEnableM}
N 50 905 100 905 {lab=CLK}
C {lab_pin.sym} 50 905 0 0 {name=l25 lab=CLK}
N 50 945 100 945 {lab=DLY6}
C {lab_pin.sym} 50 945 0 0 {name=l26 lab=DLY6}
N 340 925 390 925 {lab=EN_M}
C {lab_pin.sym} 390 925 0 1 {name=l27 lab=EN_M}
N 220 785 220 825 {lab=VDD}
C {lab_pin.sym} 220 785 0 0 {name=l28 lab=VDD}
N 220 1025 220 1065 {lab=GND}
C {lab_pin.sym} 220 1065 0 0 {name=l29 lab=GND}
C {AND2_COMPACT.sym} 650 925 0 0 {name=xEnableS}
N 450 905 500 905 {lab=CLK}
C {lab_pin.sym} 450 905 0 0 {name=l30 lab=CLK}
N 450 945 500 945 {lab=DLY6}
C {lab_pin.sym} 450 945 0 0 {name=l31 lab=DLY6}
N 800 925 850 925 {lab=EN_S}
C {lab_pin.sym} 850 925 0 1 {name=l32 lab=EN_S}
N 650 815 650 855 {lab=VDD}
C {lab_pin.sym} 650 815 0 0 {name=l33 lab=VDD}
N 650 995 650 1035 {lab=GND}
C {lab_pin.sym} 650 1035 0 0 {name=l34 lab=GND}
T {Maestro transparente durante fase baja} 20 1115 0 0 0.28 0.28 {}
T {Esclavo transparente durante fase alta} 530 1115 0 0 0.28 0.28 {}
C {LATCH_D.sym} 220 1320 0 0 {name=xMaster}
N 50 1300 100 1300 {lab=D}
C {lab_pin.sym} 50 1300 0 0 {name=l35 lab=D}
N 50 1340 100 1340 {lab=EN_M}
C {lab_pin.sym} 50 1340 0 0 {name=l36 lab=EN_M}
N 340 1300 390 1300 {lab=QM}
C {lab_pin.sym} 390 1300 0 1 {name=l37 lab=QM}
N 340 1340 390 1340 {lab=QMB}
C {lab_pin.sym} 390 1340 0 1 {name=l38 lab=QMB}
N 220 1180 220 1220 {lab=VDD}
C {lab_pin.sym} 220 1180 0 0 {name=l39 lab=VDD}
N 220 1420 220 1460 {lab=GND}
C {lab_pin.sym} 220 1460 0 0 {name=l40 lab=GND}
C {LATCH_D.sym} 730 1320 0 0 {name=xSlave}
N 560 1300 610 1300 {lab=QM}
C {lab_pin.sym} 560 1300 0 0 {name=l41 lab=QM}
N 560 1340 610 1340 {lab=EN_S}
C {lab_pin.sym} 560 1340 0 0 {name=l42 lab=EN_S}
N 850 1300 900 1300 {lab=Q}
C {lab_pin.sym} 900 1300 0 1 {name=l43 lab=Q}
N 850 1340 900 1340 {lab=Qbar}
C {lab_pin.sym} 900 1340 0 1 {name=l44 lab=Qbar}
N 730 1180 730 1220 {lab=VDD}
C {lab_pin.sym} 730 1180 0 0 {name=l45 lab=VDD}
N 730 1420 730 1460 {lab=GND}
C {lab_pin.sym} 730 1460 0 0 {name=l46 lab=GND}
