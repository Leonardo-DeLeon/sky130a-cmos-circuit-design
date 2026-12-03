v {xschem version=3.4.8RC file_version=1.2}
G {}
K {}
V {}
S {}
E {}
T {Operacional CMOS de dos etapas | SKY130A} 60 0 0 0 0.5 0.5 {}
T {Espejo PMOS 1:1   ·   M3A M4A M4B M3B} 60 145 0 0 0.3 0.3 {}
T {Par diferencial   ·   M1A M2A M2B M1B} 60 330 0 0 0.3 0.3 {}
T {Referencia de corriente externa aplicada a IREF   ·   Espejo NMOS integrado} 60 525 0 0 0.3 0.3 {}
C {ipin.sym} 150 85 0 0 {name=p1 lab=VINP}
C {ipin.sym} 300 85 0 0 {name=p2 lab=VINN}
C {opin.sym} 450 85 0 0 {name=p3 lab=VOUT}
C {iopin.sym} 600 85 0 0 {name=p4 lab=VDD}
C {iopin.sym} 750 85 0 0 {name=p5 lab=GND}
C {iopin.sym} 900 85 0 0 {name=p6 lab=IREF}
C {sky130_fd_pr/pfet_01v8.sym} 140 245 0 0 {name=M3A W=3 L=1 nf=1 mult=1 ad=1.5 as=1.5 pd=7 ps=7 nrd=0.166666666667 nrs=0.166666666667 sa=0 sb=0 sd=0 model=pfet_01v8 spiceprefix=X}
N 160 215 160 180 {lab=VDD}
C {lab_pin.sym} 160 180 0 1 {name=lM3AU lab=VDD}
N 160 275 160 310 {lab=NX}
C {lab_pin.sym} 160 310 0 1 {name=lM3AL lab=NX}
N 120 245 70 245 {lab=NX}
C {lab_pin.sym} 70 245 0 0 {name=lM3AG lab=NX}
N 160 245 198 245 {lab=VDD}
C {lab_pin.sym} 198 245 0 1 {name=lM3AB lab=VDD}
C {sky130_fd_pr/pfet_01v8.sym} 370 245 0 0 {name=M4A W=3 L=1 nf=1 mult=1 ad=1.5 as=1.5 pd=7 ps=7 nrd=0.166666666667 nrs=0.166666666667 sa=0 sb=0 sd=0 model=pfet_01v8 spiceprefix=X}
N 390 215 390 180 {lab=VDD}
C {lab_pin.sym} 390 180 0 1 {name=lM4AU lab=VDD}
N 390 275 390 310 {lab=N1}
C {lab_pin.sym} 390 310 0 1 {name=lM4AL lab=N1}
N 350 245 300 245 {lab=NX}
C {lab_pin.sym} 300 245 0 0 {name=lM4AG lab=NX}
N 390 245 428 245 {lab=VDD}
C {lab_pin.sym} 428 245 0 1 {name=lM4AB lab=VDD}
C {sky130_fd_pr/pfet_01v8.sym} 600 245 0 0 {name=M4B W=3 L=1 nf=1 mult=1 ad=1.5 as=1.5 pd=7 ps=7 nrd=0.166666666667 nrs=0.166666666667 sa=0 sb=0 sd=0 model=pfet_01v8 spiceprefix=X}
N 620 215 620 180 {lab=VDD}
C {lab_pin.sym} 620 180 0 1 {name=lM4BU lab=VDD}
N 620 275 620 310 {lab=N1}
C {lab_pin.sym} 620 310 0 1 {name=lM4BL lab=N1}
N 580 245 530 245 {lab=NX}
C {lab_pin.sym} 530 245 0 0 {name=lM4BG lab=NX}
N 620 245 658 245 {lab=VDD}
C {lab_pin.sym} 658 245 0 1 {name=lM4BB lab=VDD}
C {sky130_fd_pr/pfet_01v8.sym} 830 245 0 0 {name=M3B W=3 L=1 nf=1 mult=1 ad=1.5 as=1.5 pd=7 ps=7 nrd=0.166666666667 nrs=0.166666666667 sa=0 sb=0 sd=0 model=pfet_01v8 spiceprefix=X}
N 850 215 850 180 {lab=VDD}
C {lab_pin.sym} 850 180 0 1 {name=lM3BU lab=VDD}
N 850 275 850 310 {lab=NX}
C {lab_pin.sym} 850 310 0 1 {name=lM3BL lab=NX}
N 810 245 760 245 {lab=NX}
C {lab_pin.sym} 760 245 0 0 {name=lM3BG lab=NX}
N 850 245 888 245 {lab=VDD}
C {lab_pin.sym} 888 245 0 1 {name=lM3BB lab=VDD}
C {sky130_fd_pr/nfet_01v8.sym} 140 430 0 0 {name=M1A W=2 L=1 nf=1 mult=1 ad=1 as=1 pd=5 ps=5 nrd=0.25 nrs=0.25 sa=0 sb=0 sd=0 model=nfet_01v8 spiceprefix=X}
N 160 400 160 365 {lab=NX}
C {lab_pin.sym} 160 365 0 1 {name=lM1AU lab=NX}
N 160 460 160 495 {lab=TAIL}
C {lab_pin.sym} 160 495 0 1 {name=lM1AL lab=TAIL}
N 120 430 70 430 {lab=VINN}
C {lab_pin.sym} 70 430 0 0 {name=lM1AG lab=VINN}
N 160 430 198 430 {lab=GND}
C {lab_pin.sym} 198 430 0 1 {name=lM1AB lab=GND}
C {sky130_fd_pr/nfet_01v8.sym} 370 430 0 0 {name=M2A W=2 L=1 nf=1 mult=1 ad=1 as=1 pd=5 ps=5 nrd=0.25 nrs=0.25 sa=0 sb=0 sd=0 model=nfet_01v8 spiceprefix=X}
N 390 400 390 365 {lab=N1}
C {lab_pin.sym} 390 365 0 1 {name=lM2AU lab=N1}
N 390 460 390 495 {lab=TAIL}
C {lab_pin.sym} 390 495 0 1 {name=lM2AL lab=TAIL}
N 350 430 300 430 {lab=VINP}
C {lab_pin.sym} 300 430 0 0 {name=lM2AG lab=VINP}
N 390 430 428 430 {lab=GND}
C {lab_pin.sym} 428 430 0 1 {name=lM2AB lab=GND}
C {sky130_fd_pr/nfet_01v8.sym} 600 430 0 0 {name=M2B W=2 L=1 nf=1 mult=1 ad=1 as=1 pd=5 ps=5 nrd=0.25 nrs=0.25 sa=0 sb=0 sd=0 model=nfet_01v8 spiceprefix=X}
N 620 400 620 365 {lab=N1}
C {lab_pin.sym} 620 365 0 1 {name=lM2BU lab=N1}
N 620 460 620 495 {lab=TAIL}
C {lab_pin.sym} 620 495 0 1 {name=lM2BL lab=TAIL}
N 580 430 530 430 {lab=VINP}
C {lab_pin.sym} 530 430 0 0 {name=lM2BG lab=VINP}
N 620 430 658 430 {lab=GND}
C {lab_pin.sym} 658 430 0 1 {name=lM2BB lab=GND}
C {sky130_fd_pr/nfet_01v8.sym} 830 430 0 0 {name=M1B W=2 L=1 nf=1 mult=1 ad=1 as=1 pd=5 ps=5 nrd=0.25 nrs=0.25 sa=0 sb=0 sd=0 model=nfet_01v8 spiceprefix=X}
N 850 400 850 365 {lab=NX}
C {lab_pin.sym} 850 365 0 1 {name=lM1BU lab=NX}
N 850 460 850 495 {lab=TAIL}
C {lab_pin.sym} 850 495 0 1 {name=lM1BL lab=TAIL}
N 810 430 760 430 {lab=VINN}
C {lab_pin.sym} 760 430 0 0 {name=lM1BG lab=VINN}
N 850 430 888 430 {lab=GND}
C {lab_pin.sym} 888 430 0 1 {name=lM1BB lab=GND}
C {sky130_fd_pr/nfet_01v8.sym} 370 620 0 0 {name=M5 W=4 L=2 nf=1 mult=1 ad=2 as=2 pd=9 ps=9 nrd=0.125 nrs=0.125 sa=0 sb=0 sd=0 model=nfet_01v8 spiceprefix=X}
N 390 590 390 555 {lab=TAIL}
C {lab_pin.sym} 390 555 0 1 {name=lM5U lab=TAIL}
N 390 650 390 685 {lab=GND}
C {lab_pin.sym} 390 685 0 1 {name=lM5L lab=GND}
N 350 620 300 620 {lab=IREF}
C {lab_pin.sym} 300 620 0 0 {name=lM5G lab=IREF}
N 390 620 428 620 {lab=GND}
C {lab_pin.sym} 428 620 0 1 {name=lM5B lab=GND}
C {sky130_fd_pr/nfet_01v8.sym} 140 620 0 0 {name=M6 W=2 L=2 nf=1 mult=1 ad=1 as=1 pd=5 ps=5 nrd=0.25 nrs=0.25 sa=0 sb=0 sd=0 model=nfet_01v8 spiceprefix=X}
N 160 590 160 555 {lab=IREF}
C {lab_pin.sym} 160 555 0 1 {name=lM6U lab=IREF}
N 160 650 160 685 {lab=GND}
C {lab_pin.sym} 160 685 0 1 {name=lM6L lab=GND}
N 120 620 70 620 {lab=IREF}
C {lab_pin.sym} 70 620 0 0 {name=lM6G lab=IREF}
N 160 620 198 620 {lab=GND}
C {lab_pin.sym} 198 620 0 1 {name=lM6B lab=GND}
C {sky130_fd_pr/pfet_01v8.sym} 1120 245 0 0 {name=M7 W=36 L=1 nf=1 mult=1 ad=18 as=18 pd=73 ps=73 nrd=0.0138888888889 nrs=0.0138888888889 sa=0 sb=0 sd=0 model=pfet_01v8 spiceprefix=X}
N 1140 215 1140 180 {lab=VDD}
C {lab_pin.sym} 1140 180 0 1 {name=lM7U lab=VDD}
N 1140 275 1140 310 {lab=VOUT}
C {lab_pin.sym} 1140 310 0 1 {name=lM7L lab=VOUT}
N 1100 245 1050 245 {lab=N1}
C {lab_pin.sym} 1050 245 0 0 {name=lM7G lab=N1}
N 1140 245 1178 245 {lab=VDD}
C {lab_pin.sym} 1178 245 0 1 {name=lM7B lab=VDD}
C {sky130_fd_pr/nfet_01v8.sym} 1120 430 0 0 {name=M8 W=12 L=2 nf=1 mult=1 ad=6 as=6 pd=25 ps=25 nrd=0.0416666666667 nrs=0.0416666666667 sa=0 sb=0 sd=0 model=nfet_01v8 spiceprefix=X}
N 1140 400 1140 365 {lab=VOUT}
C {lab_pin.sym} 1140 365 0 1 {name=lM8U lab=VOUT}
N 1140 460 1140 495 {lab=GND}
C {lab_pin.sym} 1140 495 0 1 {name=lM8L lab=GND}
N 1100 430 1050 430 {lab=IREF}
C {lab_pin.sym} 1050 430 0 0 {name=lM8G lab=IREF}
N 1140 430 1178 430 {lab=GND}
C {lab_pin.sym} 1178 430 0 1 {name=lM8B lab=GND}
T {Fuente común PMOS} 1060 145 0 0 0.3 0.3 {}
T {Compensación Miller} 1060 535 0 0 0.3 0.3 {}
C {sky130_fd_pr/cap_mim_m3_1.sym} 1120 620 0 0 {name=CC model=cap_mim_m3_1 W=22 L=22 MF=1 spiceprefix=X}
N 1120 550 1120 590 {lab=N1}
C {lab_pin.sym} 1120 550 0 0 {name=lc0 lab=N1}
N 1120 650 1120 695 {lab=VOUT}
C {lab_pin.sym} 1120 695 0 0 {name=lc1 lab=VOUT}
