v {xschem version=3.4.8RC file_version=1.3}
G {}
K {}
V {}
S {}
F {}
E {}
T {Contador ascendente síncrono módulo 16} 0 -145 0 0 0.48 0.48 {}
C {ipin.sym} 20 -60 0 0 {name=p1 lab=CLK}
C {ipin.sym} 150 -60 0 0 {name=p2 lab=RST}
C {opin.sym} 280 -60 0 0 {name=p3 lab=Q0}
C {opin.sym} 410 -60 0 0 {name=p4 lab=Q1}
C {opin.sym} 540 -60 0 0 {name=p5 lab=Q2}
C {opin.sym} 670 -60 0 0 {name=p6 lab=Q3}
C {iopin.sym} 800 -60 0 0 {name=p7 lab=VDD}
C {iopin.sym} 930 -60 0 0 {name=p8 lab=GND}
T {CLK común por flanco ascendente. RST síncrono activo en HIGH. Q0 LSB, Q3 MSB.} 20 12 0 0 0.28 0.28 {}
T {T0 = 1    T1 = Q0    T2 = Q0 AND Q1    T3 = T2 AND Q2} 20 43 0 0 0.28 0.28 {}
T {J = NRST AND T    K = RST OR T} 20 74 0 0 0.28 0.28 {}
T {Bit 0} 15 286 0 0 0.28 0.28 {}
C {inver.sym} 1350 300 0 0 {name=xNotReset}
N 1180 300 1230 300 {lab=RST}
C {lab_pin.sym} 1180 300 0 0 {name=l1 lab=RST}
N 1350 160 1350 200 {lab=VDD}
C {lab_pin.sym} 1350 160 0 0 {name=l2 lab=VDD}
N 1350 400 1350 440 {lab=GND}
C {lab_pin.sym} 1350 440 0 0 {name=l3 lab=GND}
N 1470 300 1520 300 {lab=NRST}
C {lab_pin.sym} 1520 300 0 1 {name=l4 lab=NRST}
C {JK_FF.sym} 1910 300 0 0 {name=xBit0}
N 1740 260 1790 260 {lab=NRST}
C {lab_pin.sym} 1740 260 0 0 {name=l5 lab=NRST}
N 1740 300 1790 300 {lab=VDD}
C {lab_pin.sym} 1740 300 0 0 {name=l6 lab=VDD}
N 1740 340 1790 340 {lab=CLK}
C {lab_pin.sym} 1740 340 0 0 {name=l7 lab=CLK}
N 2030 280 2080 280 {lab=Q0}
C {lab_pin.sym} 2080 280 0 1 {name=l8 lab=Q0}
N 2030 320 2080 320 {lab=QB0}
C {lab_pin.sym} 2080 320 0 1 {name=l9 lab=QB0}
N 1910 160 1910 200 {lab=VDD}
C {lab_pin.sym} 1910 160 0 0 {name=l10 lab=VDD}
N 1910 400 1910 440 {lab=GND}
C {lab_pin.sym} 1910 440 0 0 {name=l11 lab=GND}
T {Bit 1} 15 676 0 0 0.28 0.28 {}
C {AND2_COMPACT.sym} 840 690 0 0 {name=xSet1}
N 640 670 690 670 {lab=NRST}
C {lab_pin.sym} 640 670 0 0 {name=l12 lab=NRST}
N 640 710 690 710 {lab=Q0}
C {lab_pin.sym} 640 710 0 0 {name=l13 lab=Q0}
N 990 690 1040 690 {lab=J1}
C {lab_pin.sym} 1040 690 0 1 {name=l14 lab=J1}
N 840 580 840 620 {lab=VDD}
C {lab_pin.sym} 840 580 0 0 {name=l15 lab=VDD}
N 840 760 840 800 {lab=GND}
C {lab_pin.sym} 840 800 0 0 {name=l16 lab=GND}
C {OR2.sym} 1350 690 0 0 {name=xReset1}
N 1180 670 1230 670 {lab=RST}
C {lab_pin.sym} 1180 670 0 0 {name=l17 lab=RST}
N 1180 710 1230 710 {lab=Q0}
C {lab_pin.sym} 1180 710 0 0 {name=l18 lab=Q0}
N 1470 690 1520 690 {lab=K1}
C {lab_pin.sym} 1520 690 0 1 {name=l19 lab=K1}
N 1350 550 1350 590 {lab=VDD}
C {lab_pin.sym} 1350 550 0 0 {name=l20 lab=VDD}
N 1350 790 1350 830 {lab=GND}
C {lab_pin.sym} 1350 830 0 0 {name=l21 lab=GND}
C {JK_FF.sym} 1910 690 0 0 {name=xBit1}
N 1740 650 1790 650 {lab=J1}
C {lab_pin.sym} 1740 650 0 0 {name=l22 lab=J1}
N 1740 690 1790 690 {lab=K1}
C {lab_pin.sym} 1740 690 0 0 {name=l23 lab=K1}
N 1740 730 1790 730 {lab=CLK}
C {lab_pin.sym} 1740 730 0 0 {name=l24 lab=CLK}
N 2030 670 2080 670 {lab=Q1}
C {lab_pin.sym} 2080 670 0 1 {name=l25 lab=Q1}
N 2030 710 2080 710 {lab=QB1}
C {lab_pin.sym} 2080 710 0 1 {name=l26 lab=QB1}
N 1910 550 1910 590 {lab=VDD}
C {lab_pin.sym} 1910 550 0 0 {name=l27 lab=VDD}
N 1910 790 1910 830 {lab=GND}
C {lab_pin.sym} 1910 830 0 0 {name=l28 lab=GND}
T {Bit 2} 15 1066 0 0 0.28 0.28 {}
C {AND2_COMPACT.sym} 330 1080 0 0 {name=xT2}
N 130 1060 180 1060 {lab=Q0}
C {lab_pin.sym} 130 1060 0 0 {name=l29 lab=Q0}
N 130 1100 180 1100 {lab=Q1}
C {lab_pin.sym} 130 1100 0 0 {name=l30 lab=Q1}
N 480 1080 530 1080 {lab=T2}
C {lab_pin.sym} 530 1080 0 1 {name=l31 lab=T2}
N 330 970 330 1010 {lab=VDD}
C {lab_pin.sym} 330 970 0 0 {name=l32 lab=VDD}
N 330 1150 330 1190 {lab=GND}
C {lab_pin.sym} 330 1190 0 0 {name=l33 lab=GND}
C {AND2_COMPACT.sym} 840 1080 0 0 {name=xSet2}
N 640 1060 690 1060 {lab=NRST}
C {lab_pin.sym} 640 1060 0 0 {name=l34 lab=NRST}
N 640 1100 690 1100 {lab=T2}
C {lab_pin.sym} 640 1100 0 0 {name=l35 lab=T2}
N 990 1080 1040 1080 {lab=J2}
C {lab_pin.sym} 1040 1080 0 1 {name=l36 lab=J2}
N 840 970 840 1010 {lab=VDD}
C {lab_pin.sym} 840 970 0 0 {name=l37 lab=VDD}
N 840 1150 840 1190 {lab=GND}
C {lab_pin.sym} 840 1190 0 0 {name=l38 lab=GND}
C {OR2.sym} 1350 1080 0 0 {name=xReset2}
N 1180 1060 1230 1060 {lab=RST}
C {lab_pin.sym} 1180 1060 0 0 {name=l39 lab=RST}
N 1180 1100 1230 1100 {lab=T2}
C {lab_pin.sym} 1180 1100 0 0 {name=l40 lab=T2}
N 1470 1080 1520 1080 {lab=K2}
C {lab_pin.sym} 1520 1080 0 1 {name=l41 lab=K2}
N 1350 940 1350 980 {lab=VDD}
C {lab_pin.sym} 1350 940 0 0 {name=l42 lab=VDD}
N 1350 1180 1350 1220 {lab=GND}
C {lab_pin.sym} 1350 1220 0 0 {name=l43 lab=GND}
C {JK_FF.sym} 1910 1080 0 0 {name=xBit2}
N 1740 1040 1790 1040 {lab=J2}
C {lab_pin.sym} 1740 1040 0 0 {name=l44 lab=J2}
N 1740 1080 1790 1080 {lab=K2}
C {lab_pin.sym} 1740 1080 0 0 {name=l45 lab=K2}
N 1740 1120 1790 1120 {lab=CLK}
C {lab_pin.sym} 1740 1120 0 0 {name=l46 lab=CLK}
N 2030 1060 2080 1060 {lab=Q2}
C {lab_pin.sym} 2080 1060 0 1 {name=l47 lab=Q2}
N 2030 1100 2080 1100 {lab=QB2}
C {lab_pin.sym} 2080 1100 0 1 {name=l48 lab=QB2}
N 1910 940 1910 980 {lab=VDD}
C {lab_pin.sym} 1910 940 0 0 {name=l49 lab=VDD}
N 1910 1180 1910 1220 {lab=GND}
C {lab_pin.sym} 1910 1220 0 0 {name=l50 lab=GND}
T {Bit 3} 15 1456 0 0 0.28 0.28 {}
C {AND2_COMPACT.sym} 330 1470 0 0 {name=xT3}
N 130 1450 180 1450 {lab=T2}
C {lab_pin.sym} 130 1450 0 0 {name=l51 lab=T2}
N 130 1490 180 1490 {lab=Q2}
C {lab_pin.sym} 130 1490 0 0 {name=l52 lab=Q2}
N 480 1470 530 1470 {lab=T3}
C {lab_pin.sym} 530 1470 0 1 {name=l53 lab=T3}
N 330 1360 330 1400 {lab=VDD}
C {lab_pin.sym} 330 1360 0 0 {name=l54 lab=VDD}
N 330 1540 330 1580 {lab=GND}
C {lab_pin.sym} 330 1580 0 0 {name=l55 lab=GND}
C {AND2_COMPACT.sym} 840 1470 0 0 {name=xSet3}
N 640 1450 690 1450 {lab=NRST}
C {lab_pin.sym} 640 1450 0 0 {name=l56 lab=NRST}
N 640 1490 690 1490 {lab=T3}
C {lab_pin.sym} 640 1490 0 0 {name=l57 lab=T3}
N 990 1470 1040 1470 {lab=J3}
C {lab_pin.sym} 1040 1470 0 1 {name=l58 lab=J3}
N 840 1360 840 1400 {lab=VDD}
C {lab_pin.sym} 840 1360 0 0 {name=l59 lab=VDD}
N 840 1540 840 1580 {lab=GND}
C {lab_pin.sym} 840 1580 0 0 {name=l60 lab=GND}
C {OR2.sym} 1350 1470 0 0 {name=xReset3}
N 1180 1450 1230 1450 {lab=RST}
C {lab_pin.sym} 1180 1450 0 0 {name=l61 lab=RST}
N 1180 1490 1230 1490 {lab=T3}
C {lab_pin.sym} 1180 1490 0 0 {name=l62 lab=T3}
N 1470 1470 1520 1470 {lab=K3}
C {lab_pin.sym} 1520 1470 0 1 {name=l63 lab=K3}
N 1350 1330 1350 1370 {lab=VDD}
C {lab_pin.sym} 1350 1330 0 0 {name=l64 lab=VDD}
N 1350 1570 1350 1610 {lab=GND}
C {lab_pin.sym} 1350 1610 0 0 {name=l65 lab=GND}
C {JK_FF.sym} 1910 1470 0 0 {name=xBit3}
N 1740 1430 1790 1430 {lab=J3}
C {lab_pin.sym} 1740 1430 0 0 {name=l66 lab=J3}
N 1740 1470 1790 1470 {lab=K3}
C {lab_pin.sym} 1740 1470 0 0 {name=l67 lab=K3}
N 1740 1510 1790 1510 {lab=CLK}
C {lab_pin.sym} 1740 1510 0 0 {name=l68 lab=CLK}
N 2030 1450 2080 1450 {lab=Q3}
C {lab_pin.sym} 2080 1450 0 1 {name=l69 lab=Q3}
N 2030 1490 2080 1490 {lab=QB3}
C {lab_pin.sym} 2080 1490 0 1 {name=l70 lab=QB3}
N 1910 1330 1910 1370 {lab=VDD}
C {lab_pin.sym} 1910 1330 0 0 {name=l71 lab=VDD}
N 1910 1570 1910 1610 {lab=GND}
C {lab_pin.sym} 1910 1610 0 0 {name=l72 lab=GND}
