v {xschem version=3.4.8RC file_version=1.3}
G {}
K {}
V {}
S {}
F {}
E {}
N -180 -50 -150 -50 {lab=A}
N 20 -230 20 -190 {lab=VDD}
N -180 30 -150 30 {lab=B}
N 20 200 20 240 {lab=0}
N 260 -10 300 -10 {lab=Z}
N -480 150 -480 170 {lab=0}
N -480 -150 -480 -120 {lab=0}
N -480 10 -480 30 {lab=0}
N -480 -230 -480 -210 {lab=A}
N -480 -70 -480 -50 {lab=B}
N -480 70 -480 90 {lab=VDD}
C {lab_pin.sym} -180 -50 0 0 {name=p1 sig_type=std_logic lab=A}
C {lab_pin.sym} 20 -230 0 0 {name=p2 sig_type=std_logic lab=VDD}
C {lab_pin.sym} -180 30 0 0 {name=p3 sig_type=std_logic lab=B}
C {lab_pin.sym} 300 -10 2 0 {name=p5 sig_type=std_logic lab=Z}
C {NAND.sym} 280 280 0 0 {name=x1}
C {vsource.sym} -480 -180 0 0 {name=VA value="pulse(0 1.8 0 1n 1n 10n 20n)" savecurrent=false}
C {vsource.sym} -480 -20 0 0 {name=VB value="pulse(0 1.8 0 1n 1n 20n 40n)" savecurrent=false}
C {vsource.sym} -480 120 0 0 {name=VDD value=1.8 savecurrent=false}
C {gnd.sym} -480 170 0 0 {name=l1 lab=0}
C {gnd.sym} -480 30 0 0 {name=l2 lab=0}
C {gnd.sym} -480 -120 0 0 {name=l3 lab=0}
C {lab_pin.sym} -480 -230 0 0 {name=p6 sig_type=std_logic lab=A}
C {lab_pin.sym} -480 -70 0 0 {name=p7 sig_type=std_logic lab=B}
C {lab_pin.sym} -480 70 0 0 {name=p8 sig_type=std_logic lab=VDD}
C {code.sym} -240 -260 0 0 {name=spice1 only_toplevel=false value="
.lib /usr/local/share/pdk/sky130A/libs.tech/ngspice/sky130.lib.spice tt

.control
tran 0.1n 80n
plot v(A)
plot v(B)
plot v(Z)
.endc
.saveall
"
}
C {gnd.sym} 20 240 0 0 {name=l4 lab=0}
