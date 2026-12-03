v {xschem version=3.4.8RC file_version=1.2}
G {}
K {}
V {}
S {}
E {}
T {Banco analógico · Seguidor NMOS con sumidero NMOS} 0 -140 0 0 0.42 0.42 {}
T {SKY130A TT · 1.8 V · 27 °C · Carga nominal 10 fF} 0 -85 0 0 0.28 0.28 {}
C {SOURCE_FOLLOWER.sym} 460 140 0 0 {name=xDUT}
C {lab_pin.sym} 330 140 0 0 {name=l1 lab=VIN}
C {lab_pin.sym} 590 140 0 1 {name=l2 lab=VOUT}
C {gnd.sym} 460 230 0 0 {name=g1 lab=0}
C {vsource.sym} 80 50 0 0 {name=VVDD value=1.8}
C {lab_pin.sym} 80 20 0 0 {name=l3 lab=VDD}
C {gnd.sym} 80 80 0 0 {name=g2 lab=0}
C {vsource.sym} 80 160 0 0 {name=VIN value="DC 'VB' AC 'VAC' SIN('VB' 'VA' 'FTR')" hide_texts=true}
C {lab_pin.sym} 80 130 0 0 {name=l4 lab=VIN}
C {gnd.sym} 80 190 0 0 {name=g3 lab=0}
T {Vin DC + AC + seno} 110 154 0 0 0.22 0.22 {}
C {capa.sym} 720 165 0 0 {name=CLOAD value="'CL'" m=1}
C {lab_pin.sym} 720 135 0 0 {name=l5 lab=VOUT}
C {gnd.sym} 720 195 0 0 {name=g4 lab=0}
C {lab_pin.sym} 460 50 0 0 {name=l6 lab=VDD}
C {lab_pin.sym} 330 100 0 0 {name=l7 lab=VBIAS}
C {vsource.sym} 80 275 0 0 {name=VBIAS value="'VP'"}
C {lab_pin.sym} 80 245 0 0 {name=l8 lab=VBIAS}
C {gnd.sym} 80 305 0 0 {name=g5 lab=0}
C {code_shown.sym} 0 365 0 0 {name=SIM only_toplevel=true value=".lib /usr/local/share/pdk/sky130A/libs.tech/ngspice/sky130.lib.spice tt
.temp 27
.options klu itl1=1000 itl2=1000 reltol=1e-7 abstol=1e-15 vntol=1e-9
.param VB=1.35 VP=0.75 VAC=1 VA=0.001 FTR=1e6 CL=10f
.op
.dc VIN 0 1.8 0.001
.ac dec 100 1k 100G
.tran 1n 8u 0 1n"}
