v {xschem version=3.4.8RC file_version=1.3}
G {}
K {}
V {}
S {}
F {}
E {}
T {XNOR3 | SKY130 TT | 1.8 V | 27 C | carga 5 fF} -450 -420 0 0 0.35 0.35 {}
T {000,001,010,011,100,101,110,111; muestras cada 20 ns desde 10 ns} -450 -370 0 0 0.35 0.35 {}
C {XNOR_3ENTRADAS.sym} 100 0 0 0 {name=xDUT}
N -40 -50 -100 -50 {lab=A}
C {lab_pin.sym} -100 -50 0 0 {name=l1 lab=A}
N -40 0 -100 0 {lab=B}
C {lab_pin.sym} -100 0 0 0 {name=l2 lab=B}
N -40 50 -100 50 {lab=C}
C {lab_pin.sym} -100 50 0 0 {name=l3 lab=C}
N 100 -120 100 -160 {lab=VDD}
C {lab_pin.sym} 100 -160 0 0 {name=l4 lab=VDD}
N 100 120 100 160 {lab=0}
C {lab_pin.sym} 100 160 0 0 {name=l5 lab=0}
N 290 0 350 0 {lab=Y}
C {lab_pin.sym} 350 0 0 0 {name=l6 lab=Y}
C {vsource.sym} -400 -220 0 0 {name=VA value="PULSE(0 1.8 80n 1n 1n 79n 160n)" savecurrent=false}
N -400 -250 -400 -290 {lab=A}
C {lab_pin.sym} -400 -290 0 0 {name=l7 lab=A}
C {gnd.sym} -400 -190 0 0 {name=gA lab=0}
C {vsource.sym} -400 -20 0 0 {name=VB value="PULSE(0 1.8 40n 1n 1n 39n 80n)" savecurrent=false}
N -400 -50 -400 -90 {lab=B}
C {lab_pin.sym} -400 -90 0 0 {name=l8 lab=B}
C {gnd.sym} -400 10 0 0 {name=gB lab=0}
C {vsource.sym} -400 180 0 0 {name=VC value="PULSE(0 1.8 20n 1n 1n 19n 40n)" savecurrent=false}
N -400 150 -400 110 {lab=C}
C {lab_pin.sym} -400 110 0 0 {name=l9 lab=C}
C {gnd.sym} -400 210 0 0 {name=gC lab=0}
C {vsource.sym} -400 380 0 0 {name=VVDD value="1.8" savecurrent=false}
N -400 350 -400 310 {lab=VDD}
C {lab_pin.sym} -400 310 0 0 {name=l10 lab=VDD}
C {gnd.sym} -400 410 0 0 {name=gVDD lab=0}
C {capa.sym} 380 90 0 0 {name=Cload m=1 value=5f}
N 380 60 380 20 {lab=Y}
C {lab_pin.sym} 380 20 0 0 {name=l11 lab=Y}
C {gnd.sym} 380 120 0 0 {name=gload lab=0}
C {code_shown.sym} 650 -250 0 0 {name=SIM only_toplevel=false value=".lib /usr/local/share/pdk/sky130A/libs.tech/ngspice/sky130.lib.spice tt
.temp 27
.control
tran 0.05n 160n
set filetype=ascii
write XNOR3.raw
set wr_singlescale
set wr_vecnames
wrdata ondas.txt v(A) v(B) v(C) v(Y)
meas tran a0 FIND v(a) AT=10n
meas tran b0 FIND v(b) AT=10n
meas tran c0 FIND v(c) AT=10n
meas tran y0 FIND v(y) AT=10n
meas tran a1 FIND v(a) AT=30n
meas tran b1 FIND v(b) AT=30n
meas tran c1 FIND v(c) AT=30n
meas tran y1 FIND v(y) AT=30n
meas tran a2 FIND v(a) AT=50n
meas tran b2 FIND v(b) AT=50n
meas tran c2 FIND v(c) AT=50n
meas tran y2 FIND v(y) AT=50n
meas tran a3 FIND v(a) AT=70n
meas tran b3 FIND v(b) AT=70n
meas tran c3 FIND v(c) AT=70n
meas tran y3 FIND v(y) AT=70n
meas tran a4 FIND v(a) AT=90n
meas tran b4 FIND v(b) AT=90n
meas tran c4 FIND v(c) AT=90n
meas tran y4 FIND v(y) AT=90n
meas tran a5 FIND v(a) AT=110n
meas tran b5 FIND v(b) AT=110n
meas tran c5 FIND v(c) AT=110n
meas tran y5 FIND v(y) AT=110n
meas tran a6 FIND v(a) AT=130n
meas tran b6 FIND v(b) AT=130n
meas tran c6 FIND v(c) AT=130n
meas tran y6 FIND v(y) AT=130n
meas tran a7 FIND v(a) AT=150n
meas tran b7 FIND v(b) AT=150n
meas tran c7 FIND v(c) AT=150n
meas tran y7 FIND v(y) AT=150n
if $?batchmode
* Las ondas se guardan tambien en modo batch.
else
plot v(A) v(B) v(C) v(Y)
end
.endc
.save all
"}
