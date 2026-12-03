v {xschem version=3.4.8RC file_version=1.3}
G {}
K {}
V {}
S {}
F {}
E {}
T {RING5 · Oscilador CMOS SKY130A} 0 -210 0 0 0.52 0.52 {}
T {Cinco etapas en el lazo} 0 -150 0 0 0.3 0.3 {}
T {Buffer · tres celdas en paralelo} 1570 -150 0 0 0.3 0.3 {}
C {inver.sym} 120 0 0 0 {name=x1}
C {lab_pin.sym} 120 -100 0 0 {name=lVDD_120_-100 lab=VDD}
C {lab_pin.sym} 120 100 0 0 {name=lGND_120_100 lab=GND}
N 240 0 270 0 {lab=N1}
C {lab_pin.sym} 270 0 0 0 {name=lN1_270_0 lab=N1}
N 270 0 300 0 {lab=N1}
C {inver.sym} 420 0 0 0 {name=x2}
C {lab_pin.sym} 420 -100 0 0 {name=lVDD_420_-100 lab=VDD}
C {lab_pin.sym} 420 100 0 0 {name=lGND_420_100 lab=GND}
N 540 0 570 0 {lab=N2}
C {lab_pin.sym} 570 0 0 0 {name=lN2_570_0 lab=N2}
N 570 0 600 0 {lab=N2}
C {inver.sym} 720 0 0 0 {name=x3}
C {lab_pin.sym} 720 -100 0 0 {name=lVDD_720_-100 lab=VDD}
C {lab_pin.sym} 720 100 0 0 {name=lGND_720_100 lab=GND}
N 840 0 870 0 {lab=N3}
C {lab_pin.sym} 870 0 0 0 {name=lN3_870_0 lab=N3}
N 870 0 900 0 {lab=N3}
C {inver.sym} 1020 0 0 0 {name=x4}
C {lab_pin.sym} 1020 -100 0 0 {name=lVDD_1020_-100 lab=VDD}
C {lab_pin.sym} 1020 100 0 0 {name=lGND_1020_100 lab=GND}
N 1140 0 1170 0 {lab=N4}
C {lab_pin.sym} 1170 0 0 0 {name=lN4_1170_0 lab=N4}
N 1170 0 1200 0 {lab=N4}
C {inver.sym} 1320 0 0 0 {name=x5}
C {lab_pin.sym} 1320 -100 0 0 {name=lVDD_1320_-100 lab=VDD}
C {lab_pin.sym} 1320 100 0 0 {name=lGND_1320_100 lab=GND}
C {inver.sym} 1730 0 0 0 {name=xbuf1}
C {lab_pin.sym} 1730 -100 0 0 {name=lVDD_1730_-100 lab=VDD}
C {lab_pin.sym} 1730 100 0 0 {name=lGND_1730_100 lab=GND}
N 1540 0 1610 0 {lab=N5}
N 1850 0 1900 0 {lab=OUT}
C {inver.sym} 1730 240 0 0 {name=xbuf2}
C {lab_pin.sym} 1730 140 0 0 {name=lVDD_1730_140 lab=VDD}
C {lab_pin.sym} 1730 340 0 0 {name=lGND_1730_340 lab=GND}
N 1540 240 1610 240 {lab=N5}
N 1850 240 1900 240 {lab=OUT}
C {inver.sym} 1730 480 0 0 {name=xbuf3}
C {lab_pin.sym} 1730 380 0 0 {name=lVDD_1730_380 lab=VDD}
C {lab_pin.sym} 1730 580 0 0 {name=lGND_1730_580 lab=GND}
N 1540 480 1610 480 {lab=N5}
N 1850 480 1900 480 {lab=OUT}
N 1440 0 1470 0 {lab=N5}
N 1470 0 1540 0 {lab=N5}
C {lab_pin.sym} 1470 0 0 0 {name=lN5_1470_0 lab=N5}
N 1470 0 1470 175 {lab=N5}
N 1470 175 0 175 {lab=N5}
N 0 175 0 0 {lab=N5}
N 1540 0 1540 240 {lab=N5}
N 1540 240 1540 480 {lab=N5}
N 1900 0 1900 240 {lab=OUT}
N 1900 240 1900 480 {lab=OUT}
C {iopin.sym} 10 -100 0 0 {name=p1 lab=VDD}
C {iopin.sym} 10 100 0 0 {name=p2 lab=GND}
N 10 -100 120 -100 {lab=VDD}
N 10 100 120 100 {lab=GND}
C {opin.sym} 1960 0 0 0 {name=p3 lab=OUT}
N 1900 0 1960 0 {lab=OUT}
