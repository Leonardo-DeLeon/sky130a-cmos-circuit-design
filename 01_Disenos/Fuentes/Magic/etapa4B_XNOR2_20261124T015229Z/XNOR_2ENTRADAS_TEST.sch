v {xschem version=3.4.8RC file_version=1.3}
G {}
K {}
V {}
S {}
F {}
E {}
T {XNOR2 | Prueba funcional SKY130 tt, 27 C, 1.8 V, carga 5 fF} -500 -400 0 0 0.4 0.4 {}
T {Muestreo: 10 ns=00, 30 ns=10, 50 ns=01, 70 ns=11; repetir +80 ns.} -500 -350 0 0 0.4 0.4 {}
N -10 -30 50 -30 {lab=A}
N -10 30 50 30 {lab=B}
N 150 -140 150 -100 {lab=VDD}
N 150 100 150 140 {lab=0}
N 340 0 400 0 {lab=Y}
N -400 -230 -400 -190 {lab=A}
N -400 -30 -400 10 {lab=B}
N -400 170 -400 210 {lab=VDD}
N 380 20 380 60 {lab=Y}
C {XNOR_2ENTRADAS.sym} 100 0 0 0 {name=xDUT}
C {lab_pin.sym} -10 -30 0 0 {name=l1 sig_type=std_logic lab=A}
C {lab_pin.sym} -10 30 0 0 {name=l2 sig_type=std_logic lab=B}
C {lab_pin.sym} 150 -140 0 0 {name=l3 sig_type=std_logic lab=VDD}
C {lab_pin.sym} 150 140 0 0 {name=l4 sig_type=std_logic lab=0}
C {lab_pin.sym} 400 0 0 1 {name=l5 sig_type=std_logic lab=Y}
C {vsource.sym} -400 -160 0 0 {name=VA value="PULSE(0 1.8 20n 1n 1n 19n 40n)" savecurrent=false}
C {lab_pin.sym} -400 -230 0 0 {name=l6 sig_type=std_logic lab=A}
C {gnd.sym} -400 -130 0 0 {name=gVA lab=0}
C {vsource.sym} -400 40 0 0 {name=VB value="PULSE(0 1.8 40n 1n 1n 39n 80n)" savecurrent=false}
C {lab_pin.sym} -400 -30 0 0 {name=l7 sig_type=std_logic lab=B}
C {gnd.sym} -400 70 0 0 {name=gVB lab=0}
C {vsource.sym} -400 240 0 0 {name=VDD value="1.8" savecurrent=false}
C {lab_pin.sym} -400 170 0 0 {name=l8 sig_type=std_logic lab=VDD}
C {gnd.sym} -400 270 0 0 {name=gVDD lab=0}
C {capa.sym} 380 90 0 0 {name=Cload m=1 value=5f}
C {lab_pin.sym} 380 20 0 0 {name=l9 sig_type=std_logic lab=Y}
C {gnd.sym} 380 120 0 0 {name=gload lab=0}
C {code_shown.sym} 650 -200 0 0 {name=SIM only_toplevel=false value=".lib /usr/local/share/pdk/sky130A/libs.tech/ngspice/sky130.lib.spice tt
.temp 27
.control
tran 0.05n 160n
set filetype=ascii
write XNOR2.raw
set wr_singlescale
set wr_vecnames
wrdata ondas.txt v(A) v(B) v(Y)
meas tran a0 FIND v(a) AT=10n
meas tran b0 FIND v(b) AT=10n
meas tran y0 FIND v(y) AT=10n
meas tran a1 FIND v(a) AT=30n
meas tran b1 FIND v(b) AT=30n
meas tran y1 FIND v(y) AT=30n
meas tran a2 FIND v(a) AT=50n
meas tran b2 FIND v(b) AT=50n
meas tran y2 FIND v(y) AT=50n
meas tran a3 FIND v(a) AT=70n
meas tran b3 FIND v(b) AT=70n
meas tran y3 FIND v(y) AT=70n
meas tran a4 FIND v(a) AT=90n
meas tran b4 FIND v(b) AT=90n
meas tran y4 FIND v(y) AT=90n
meas tran a5 FIND v(a) AT=110n
meas tran b5 FIND v(b) AT=110n
meas tran y5 FIND v(y) AT=110n
meas tran a6 FIND v(a) AT=130n
meas tran b6 FIND v(b) AT=130n
meas tran y6 FIND v(y) AT=130n
meas tran a7 FIND v(a) AT=150n
meas tran b7 FIND v(b) AT=150n
meas tran y7 FIND v(y) AT=150n
* Graficas de XNOR2
plot v(A) v(B) v(Y) xlimit 0 160n ylimit -0.2 2.0
.endc
.save all
"}
