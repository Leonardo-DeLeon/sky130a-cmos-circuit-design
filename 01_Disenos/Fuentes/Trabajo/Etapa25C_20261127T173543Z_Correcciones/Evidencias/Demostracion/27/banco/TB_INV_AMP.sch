v {xschem version=3.4.8RC file_version=1.3}
G {}
K {}
V {}
S {}
F {}
E {}
T {Inversor CMOS como amplificador} 0 -140 0 0 0.52 0.52 {}
T {SKY130A TT · 1.8 V · 27 °C} 0 -90 0 0 0.3 0.3 {}
T {Fuentes y carga externas} 0 280 0 0 0.27 0.27 {}
T {DUT de la actividad 1} 335 280 0 0 0.27 0.27 {}
C {inver.sym} 410 130 0 0 {name=xDUT}
N 270 130 290 130 {lab=VIN}
C {lab_pin.sym} 270 130 0 0 {name=l1 lab=VIN}
N 410 10 410 30 {lab=VDD}
C {lab_pin.sym} 410 10 0 0 {name=l2 lab=VDD}
N 410 230 410 250 {lab=0}
C {gnd.sym} 410 250 0 0 {name=g1 lab=0}
N 530 130 600 130 {lab=VOUT}
C {lab_pin.sym} 600 130 0 1 {name=l3 lab=VOUT}
C {vsource.sym} 60 70 0 0 {name=VVDD value=1.8}
C {lab_pin.sym} 60 40 0 0 {name=l4 lab=VDD}
C {gnd.sym} 60 100 0 0 {name=g2 lab=0}
C {vsource.sym} 60 190 0 0 {name=VIN value="DC 'VB' AC 'VAC' SIN('VB' 'VA' 'FTR')" hide_texts=true}
C {lab_pin.sym} 60 160 0 0 {name=l5 lab=VIN}
C {gnd.sym} 60 220 0 0 {name=g3 lab=0}
T {DC + AC + seno} 95 182 0 0 0.22 0.22 {}
C {capa.sym} 685 190 0 0 {name=CLOAD value="'CL'" m=1}
C {lab_pin.sym} 685 160 0 0 {name=l6 lab=VOUT}
C {gnd.sym} 685 220 0 0 {name=g4 lab=0}
C {code_shown.sym} 0 335 0 0 {name=SIM only_toplevel=true value=".lib /usr/local/share/pdk/sky130A/libs.tech/ngspice/sky130.lib.spice tt
.temp 27
.options reltol=1e-7 abstol=1e-15 vntol=1e-9
.param VB=0.8191 VAC=1 VA=0.001 FTR=1e6 CL=10f
.op
.dc VIN 0 1.8 0.0001
.ac dec 100 1k 100G
.tran 1n 8u 0 1n"}
