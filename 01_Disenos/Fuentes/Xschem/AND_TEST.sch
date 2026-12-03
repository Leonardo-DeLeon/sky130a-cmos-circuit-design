v {xschem version=3.4.8RC file_version=1.3}
G {}
K {}
V {}
S {}
F {}
E {}
N 270 140 270 180 {lab=0}
N 500 0 530 0 {lab=Z}
N 270 -180 270 -140 {lab=VDD}
N -1010 -170 -550 -170 {lab=A}
N -1010 -40 -730 -40 {lab=B}
N -730 -40 -730 40 {lab=B}
N -550 -170 -540 -170 {lab=A}
N -540 -170 -540 -40 {lab=A}
N -730 40 -540 40 {lab=B}
N -370 -220 -370 -180 {lab=VDD}
N -370 210 -370 250 {lab=0}
N -130 0 80 0 {lab=#net1}
C {inver.sym} 270 130 0 0 {name=x1}
C {vsource.sym} 400 -140 0 0 {name=V1 value=1.8 savecurrent=false}
C {vdd.sym} 400 -170 0 0 {name=l1 lab=VDD}
C {gnd.sym} 400 -110 0 0 {name=l2 lab=0}
C {gnd.sym} 270 180 0 0 {name=l3 lab=0}
C {vsource.sym} -1010 -140 0 0 {name=V2 value="pulse(0 1.8 0 1n 1n 10n 20n)" savecurrent=false}
C {gnd.sym} -1010 -110 0 0 {name=l9 lab=0}
C {ipin.sym} -1010 -170 0 0 {name=A1 lab=A}
C {vsource.sym} -1010 -10 0 0 {name=V3 value="pulse(0 1.8 1n 1n 1n 20n 40n)" savecurrent=false}
C {gnd.sym} -1010 20 0 0 {name=l7 lab=0}
C {ipin.sym} -1010 -40 0 0 {name=B1 lab=B}
C {opin.sym} 530 0 0 0 {name=Z lab=Z}
C {code.sym} 60 -380 0 0 {name=spice1 only_toplevel=false value="
.lib /usr/local/share/pdk/sky130A/libs.tech/ngspice/sky130.lib.spice tt

.control
tran 100p 80n
plot v(A)
plot v(B)
plot v(Z)
.endc

.save all
"}
C {vdd.sym} 270 -180 0 0 {name=l4 lab=VDD}
C {lab_pin.sym} -540 -40 0 0 {name=p1 sig_type=std_logic lab=A}
C {lab_pin.sym} -540 40 0 0 {name=p2 sig_type=std_logic lab=B}
C {NAND.sym} -110 290 0 0 {name=x2}
C {vdd.sym} -370 -220 0 0 {name=l5 lab=VDD}
C {gnd.sym} -370 250 0 0 {name=l6 lab=0}
