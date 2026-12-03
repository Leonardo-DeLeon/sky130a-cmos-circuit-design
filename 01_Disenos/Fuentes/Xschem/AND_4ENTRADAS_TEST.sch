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
N -420 420 -420 440 {lab=D}
N -420 500 -420 520 {lab=0}
N 200 0 260 0 {lab=Z}
N -0 -180 -0 -160 {lab=VDD}
N -160 -60 -130 -60 {lab=A}
N -160 -20 -130 -20 {lab=B}
N -160 20 -130 20 {lab=C}
N -160 60 -130 60 {lab=D}
N -0 170 0 200 {lab=0}
C {vsource.sym} -420 -150 0 0 {name=VDD value=1.8 savecurrent=false}
C {vsource.sym} -420 10 0 0 {name=VA value="PULSE(0 1.8 80n 0.1n 0.1n 80n 160n)" savecurrent=false}
C {vsource.sym} -420 160 0 0 {name=VB value="PULSE(0 1.8 40n 0.1n 0.1n 40n 80n)" savecurrent=false}
C {vsource.sym} -420 310 0 0 {name=VC value="PULSE(0 1.8 20n 0.1n 0.1n 20n 40n)" savecurrent=false}
C {gnd.sym} -420 -100 0 0 {name=l1 lab=0}
C {gnd.sym} -420 60 0 0 {name=l2 lab=0}
C {gnd.sym} -420 210 0 0 {name=l3 lab=0}
C {gnd.sym} -420 370 0 0 {name=l4 lab=0}
C {lab_pin.sym} -420 -200 0 0 {name=p1 sig_type=std_logic lab=VDD}
C {lab_pin.sym} -420 -40 0 0 {name=p2 sig_type=std_logic lab=A}
C {lab_pin.sym} -420 110 0 0 {name=p3 sig_type=std_logic lab=B}
C {lab_pin.sym} -420 260 0 0 {name=p4 sig_type=std_logic lab=C}
C {lab_pin.sym} 0 -180 0 0 {name=p5 sig_type=std_logic lab=VDD}
C {lab_pin.sym} -160 -60 0 0 {name=p6 sig_type=std_logic lab=A}
C {lab_pin.sym} -160 -20 0 0 {name=p7 sig_type=std_logic lab=B}
C {lab_pin.sym} -160 20 0 0 {name=p8 sig_type=std_logic lab=C}
C {gnd.sym} 0 200 0 0 {name=l5 lab=0}
C {code.sym} -330 -230 0 0 {name=spice1 only_toplevel=false value="
.lib /usr/local/share/pdk/sky130A/libs.tech/ngspice/sky130.lib.spice tt

.control
save all
tran 0.1n 160n
plot v(A) 
plot v(B) 
plot v(C) 
plot v(D) 
plot v(Z)
.endc
"}
C {lab_pin.sym} 260 0 0 1 {name=p9 sig_type=std_logic lab=Z}
C {lab_pin.sym} -160 60 0 0 {name=p10 sig_type=std_logic lab=D}
C {vsource.sym} -420 470 0 0 {name=VD value="PULSE(0 1.8 10n 0.1n 0.1n 10n 20n)" savecurrent=false}
C {lab_pin.sym} -420 420 0 0 {name=p11 sig_type=std_logic lab=D}
C {gnd.sym} -420 520 0 0 {name=l6 lab=0}
C {AND_4ENTRADAS.sym} 70 0 0 0 {name=x1}
