v {xschem version=3.4.8RC file_version=1.3}
G {}
K {}
V {}
S {}
F {}
E {}
N -0 -240 0 -180 {lab=VDD}
N -560 -180 -560 -150 {lab=A}
N -560 -90 -560 -60 {lab=0}
N -560 30 -560 60 {lab=B}
N -560 120 -560 150 {lab=0}
N -200 -70 -170 -70 {lab=A}
N -190 50 -170 50 {lab=B}
N 0 170 0 200 {lab=0}
N 250 -10 290 -10 {lab=Z}
C {vsource.sym} -570 -270 0 0 {name=VDD value=1.8 savecurrent=false}
C {gnd.sym} -570 -240 0 0 {name=l2 lab=0}
C {gnd.sym} 0 200 0 0 {name=l3 lab=0}
C {vsource.sym} -560 -120 0 0 {name=VA value="PULSE(0 1.8 1n 1n 1n 10n 20n)" savecurrent=false}
C {gnd.sym} -560 -60 0 0 {name=l1 lab=0}
C {lab_pin.sym} -560 -180 0 0 {name=p3 sig_type=std_logic lab=A}
C {lab_pin.sym} 0 -240 0 0 {name=p2 sig_type=std_logic lab=VDD}
C {lab_pin.sym} -570 -300 0 0 {name=p1 sig_type=std_logic lab=VDD}
C {vsource.sym} -560 90 0 0 {name=VB value="PULSE(0 1.8 1n 1n 1n 20n 40n)" savecurrent=false}
C {gnd.sym} -560 150 0 0 {name=l4 lab=0}
C {lab_pin.sym} -560 30 0 0 {name=p4 sig_type=std_logic lab=B}
C {lab_pin.sym} -200 -70 0 0 {name=p5 sig_type=std_logic lab=A}
C {lab_pin.sym} -190 50 0 0 {name=p6 sig_type=std_logic lab=B}
C {code.sym} -370 -280 0 0 {name=spice only_toplevel=false value="
.lib /usr/local/share/pdk/sky130A/libs.tech/ngspice/sky130.lib.spice tt

.control
tran 0.1n 80n
plot v(A) v(B) v(Z)
.endc
.saveall
"}
C {NOR.sym} -370 -10 0 0 {name=X1}
C {lab_pin.sym} 290 -10 2 0 {name=p7 sig_type=std_logic lab=Z}
