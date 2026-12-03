v {xschem version=3.4.8RC file_version=1.3}
G {}
K {}
V {}
S {}
F {}
E {}
N -20 -130 -20 -110 {lab=VDD}
N 100 0 130 -0 {lab=Z}
N -330 60 -330 80 {lab=B}
N -330 -70 -330 -50 {lab=A}
N -130 40 -110 40 {lab=B}
N -140 -40 -110 -40 {lab=A}
C {AND.sym} 10 0 0 0 {name=x1}
C {vsource.sym} -330 -140 0 0 {name=VDD value=1.8 savecurrent=false}
C {vsource.sym} -330 -20 0 0 {name=VA value="pulse(0 1.8 0 1n 1n 10n 20n)" savecurrent=false}
C {vsource.sym} -330 110 0 0 {name=VB value="pulse(0 1.8 0 1n 1n 20n 40n)" savecurrent=false}
C {gnd.sym} -330 -110 0 0 {name=l2 lab=0}
C {gnd.sym} -330 10 0 0 {name=l3 lab=0}
C {gnd.sym} -330 140 0 0 {name=l4 lab=0}
C {gnd.sym} -20 110 0 0 {name=l5 lab=0}
C {lab_pin.sym} -330 -170 0 0 {name=p1 sig_type=std_logic lab=VDD}
C {lab_pin.sym} -20 -130 0 0 {name=p2 sig_type=std_logic lab=VDD}
C {lab_pin.sym} -330 -70 0 0 {name=p3 sig_type=std_logic lab=A}
C {lab_pin.sym} -140 -40 0 0 {name=p4 sig_type=std_logic lab=A
}
C {lab_pin.sym} -330 60 0 0 {name=p5 sig_type=std_logic lab=B}
C {lab_pin.sym} -130 40 0 0 {name=p6 sig_type=std_logic lab=B}
C {lab_pin.sym} 130 0 2 0 {name=p7 sig_type=std_logic lab=Z}
C {code.sym} -240 -240 0 0 {name=spice1 only_toplevel=false value="
.lib /usr/local/share/pdk/sky130A/libs.tech/ngspice/sky130.lib.spice tt

.control
tran 100p 80n
plot v(A)
plot v(B)
plot v(Z)
.endc

.save all
"}
