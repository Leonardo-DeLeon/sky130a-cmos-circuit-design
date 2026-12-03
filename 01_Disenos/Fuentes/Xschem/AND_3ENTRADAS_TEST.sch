v {xschem version=3.4.8RC file_version=1.3}
G {}
K {}
V {}
S {}
F {}
E {}
N -420 -120 -420 -100 {lab=0}
N -420 340 -420 370 {lab=0}
N -420 190 -420 210 {lab=0}
N -420 40 -420 60 {lab=0}
N -420 -200 -420 -180 {lab=VDD}
N -420 -40 -420 -20 {lab=A}
N -420 110 -420 130 {lab=B}
N -420 260 -420 280 {lab=C}
N -200 0 -140 0 {lab=B}
N -20 -170 -20 -150 {lab=VDD}
N 150 0 180 0 {lab=Z}
N -200 -60 -140 -60 {lab=A}
N -200 60 -140 60 {lab=C}
N -20 170 -20 210 {lab=0}
C {vsource.sym} -420 -150 0 0 {name=VDD value=1.8 savecurrent=false}
C {vsource.sym} -420 10 0 0 {name=VA value="PULSE(0 1.8 40n 0.1n 0.1n 40n 80n)" savecurrent=false}
C {vsource.sym} -420 160 0 0 {name=VB value="PULSE(0 1.8 20n 0.1n 0.1n 20n 40n)" savecurrent=false}
C {vsource.sym} -420 310 0 0 {name=VC value="PULSE(0 1.8 10n 0.1n 0.1n 10n 20n)" savecurrent=false}
C {gnd.sym} -420 -100 0 0 {name=l1 lab=0}
C {gnd.sym} -420 60 0 0 {name=l2 lab=0}
C {gnd.sym} -420 210 0 0 {name=l3 lab=0}
C {gnd.sym} -420 370 0 0 {name=l4 lab=0}
C {lab_pin.sym} -420 -200 0 0 {name=p1 sig_type=std_logic lab=VDD}
C {lab_pin.sym} -420 -40 0 0 {name=p2 sig_type=std_logic lab=A}
C {lab_pin.sym} -420 110 0 0 {name=p3 sig_type=std_logic lab=B}
C {lab_pin.sym} -420 260 0 0 {name=p4 sig_type=std_logic lab=C}
C {lab_pin.sym} -20 -170 0 0 {name=p5 sig_type=std_logic lab=VDD}
C {lab_pin.sym} -200 -60 0 0 {name=p6 sig_type=std_logic lab=A}
C {lab_pin.sym} -200 0 0 0 {name=p7 sig_type=std_logic lab=B}
C {lab_pin.sym} -200 60 0 0 {name=p8 sig_type=std_logic lab=C}
C {gnd.sym} -20 210 0 0 {name=l5 lab=0}
C {code.sym} -330 -230 0 0 {name=spice1 only_toplevel=false value="
.lib /usr/local/share/pdk/sky130A/libs.tech/ngspice/sky130.lib.spice tt

.control
save all
tran 0.1n 80n
plot v(A) 
plot v(B) 
plot v(C) 
plot v(Z)
.endc

"}
C {lab_pin.sym} 180 0 0 1 {name=p9 sig_type=std_logic lab=Z}
C {AND_3ENTRADAS.sym} 60 0 0 0 {name=x1}
