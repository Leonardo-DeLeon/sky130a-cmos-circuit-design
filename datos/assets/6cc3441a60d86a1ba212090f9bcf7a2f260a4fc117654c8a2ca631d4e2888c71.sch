v {xschem version=3.4.8RC file_version=1.2}
G {}
K {}
V {}
S {}
E {}
T {Espejo NMOS 1:1 | SKY130A | W=4 um, L=2 um} 180 50 0 0 0.4 0.4 {}
C {sky130_fd_pr/nfet_01v8.sym} 300 300 0 0 {name=M1 W=4 L=2 nf=1 mult=1 ad=1.16 as=1.16 pd=8.58 ps=8.58 nrd=0.0725 nrs=0.0725 sa=0 sb=0 sd=0 model=nfet_01v8 spiceprefix=X}
N 320 330 320 420 {}
N 320 300 380 300 {}
N 380 300 380 420 {}
N 320 420 380 420 {}
C {sky130_fd_pr/nfet_01v8.sym} 700 300 0 0 {name=M2 W=4 L=2 nf=1 mult=1 ad=1.16 as=1.16 pd=8.58 ps=8.58 nrd=0.0725 nrs=0.0725 sa=0 sb=0 sd=0 model=nfet_01v8 spiceprefix=X}
N 720 330 720 420 {}
N 720 300 780 300 {}
N 780 300 780 420 {}
N 720 420 780 420 {}
N 320 420 720 420 {}
N 280 300 240 300 {}
N 240 300 240 200 {}
N 240 200 320 200 {}
N 320 200 320 270 {}
N 320 200 640 200 {}
N 640 200 640 300 {}
N 640 300 680 300 {}
N 320 200 320 140 {}
N 720 270 720 140 {}
C {devices/iopin.sym} 320 140 0 0 {name=pIREF lab=IREF}
C {devices/iopin.sym} 720 140 0 0 {name=pID2 lab=ID2}
C {devices/iopin.sym} 520 420 0 0 {name=pGND lab=GND}
T {M1: drenador = compuerta
M2: salida de corriente (sumidero)
Fuentes y cuerpos conectados a GND} 180 490 0 0 0.3 0.3 {}
