v {xschem version=3.4.8RC file_version=1.3}
G {}
K {}
V {}
S {}
F {}
E {}
T {XOR3: TT, 27 C, 1.8 V, carga 10 fF, flancos 100 ps} -500 -340 0 0 0.3 0.3 {}
C {XOR3.sym} 100 0 0 0 {name=xDUT}
N -10 -40.0 -50 -40.0 {lab=A}
C {lab_pin.sym} -50 -40.0 0 0 {name=l1 lab=A}
N -10 0.0 -50 0.0 {lab=B}
C {lab_pin.sym} -50 0.0 0 0 {name=l2 lab=B}
N -10 40.0 -50 40.0 {lab=C}
C {lab_pin.sym} -50 40.0 0 0 {name=l3 lab=C}
N 100 -120 60 -120 {lab=VDD}
C {lab_pin.sym} 60 -120 0 0 {name=l4 lab=VDD}
N 100 120 60 120 {lab=0}
C {lab_pin.sym} 60 120 0 0 {name=l5 lab=0}
N 240 0 200 0 {lab=Y}
C {lab_pin.sym} 200 0 0 0 {name=l6 lab=Y}
C {vsource.sym} -500 0 0 0 {name=VA value="PWL(0 0.0 20n 0.0 20.1n 0.0 40n 0.0 40.1n 0.0 60n 0.0 60.1n 0.0 80n 0.0 80.1n 1.8 100n 1.8 100.1n 1.8 120n 1.8 120.1n 1.8 140n 1.8 140.1n 1.8 160n 1.8 160.1n 0.0 180n 0.0 180.1n 0.0 200n 0.0 200.1n 0.0 220n 0.0 220.1n 0.0 240n 0.0 240.1n 0.0 260n 0.0 260.1n 1.8 280n 1.8 280.1n 0.0 300n 0.0 300.1n 0.0 320n 0.0 320.1n 0.0 340n 0.0 340.1n 0.0 360n 0.0 360.1n 0.0 380n 0.0 380.1n 1.8 400n 1.8 400.1n 0.0 420n 0.0 420.1n 0.0 440n 0.0 440.1n 0.0 460n 0.0 460.1n 0.0 480n 0.0 480.1n 0.0 500n 0.0 500.1n 1.8 520n 1.8 520.1n 0.0 540n 0.0 540.1n 0.0 560n 0.0 560.1n 0.0 580n 0.0 580.1n 0.0 600n 0.0 600.1n 0.0 620n 0.0 620.1n 1.8 640n 1.8 640.1n 1.8 660n 1.8 660.1n 1.8 680n 1.8 680.1n 1.8 700n 1.8 700.1n 1.8 720n 1.8 720.1n 1.8 740n 1.8 740.1n 0.0 760n 0.0 760.1n 1.8 780n 1.8 780.1n 1.8 800n 1.8 800.1n 1.8 820n 1.8 820.1n 1.8 840n 1.8 840.1n 1.8 860n 1.8 860.1n 0.0 880n 0.0 880.1n 1.8 900n 1.8 900.1n 1.8 920n 1.8 920.1n 1.8 940n 1.8 940.1n 1.8 960n 1.8 960.1n 1.8 980n 1.8 980.1n 0.0 1000n 0.0 1000.1n 1.8 1020n 1.8 1020.1n 1.8 1040n 1.8 1040.1n 1.8 1060n 1.8 1060.1n 1.8 1080n 1.8 1080.1n 1.8 1100n 1.8 1100.1n 0.0)"}
N -500 -30 -540 -30 {lab=A}
C {lab_pin.sym} -540 -30 0 0 {name=l7 lab=A}
C {gnd.sym} -500 30 0 0 {name=g0 lab=0}
C {vsource.sym} -500 150 0 0 {name=VB value="PWL(0 0.0 20n 0.0 20.1n 0.0 40n 0.0 40.1n 1.8 60n 1.8 60.1n 1.8 80n 1.8 80.1n 0.0 100n 0.0 100.1n 0.0 120n 0.0 120.1n 1.8 140n 1.8 140.1n 1.8 160n 1.8 160.1n 0.0 180n 0.0 180.1n 0.0 200n 0.0 200.1n 0.0 220n 0.0 220.1n 1.8 240n 1.8 240.1n 0.0 260n 0.0 260.1n 0.0 280n 0.0 280.1n 0.0 300n 0.0 300.1n 0.0 320n 0.0 320.1n 0.0 340n 0.0 340.1n 1.8 360n 1.8 360.1n 0.0 380n 0.0 380.1n 0.0 400n 0.0 400.1n 1.8 420n 1.8 420.1n 1.8 440n 1.8 440.1n 1.8 460n 1.8 460.1n 0.0 480n 0.0 480.1n 1.8 500n 1.8 500.1n 1.8 520n 1.8 520.1n 1.8 540n 1.8 540.1n 1.8 560n 1.8 560.1n 1.8 580n 1.8 580.1n 0.0 600n 0.0 600.1n 1.8 620n 1.8 620.1n 1.8 640n 1.8 640.1n 0.0 660n 0.0 660.1n 0.0 680n 0.0 680.1n 0.0 700n 0.0 700.1n 1.8 720n 1.8 720.1n 0.0 740n 0.0 740.1n 0.0 760n 0.0 760.1n 0.0 780n 0.0 780.1n 0.0 800n 0.0 800.1n 0.0 820n 0.0 820.1n 1.8 840n 1.8 840.1n 0.0 860n 0.0 860.1n 0.0 880n 0.0 880.1n 1.8 900n 1.8 900.1n 1.8 920n 1.8 920.1n 1.8 940n 1.8 940.1n 0.0 960n 0.0 960.1n 1.8 980n 1.8 980.1n 1.8 1000n 1.8 1000.1n 1.8 1020n 1.8 1020.1n 1.8 1040n 1.8 1040.1n 1.8 1060n 1.8 1060.1n 0.0 1080n 0.0 1080.1n 1.8 1100n 1.8 1100.1n 1.8)"}
N -500 120 -540 120 {lab=B}
C {lab_pin.sym} -540 120 0 0 {name=l8 lab=B}
C {gnd.sym} -500 180 0 0 {name=g1 lab=0}
C {vsource.sym} -500 300 0 0 {name=VC value="PWL(0 0.0 20n 0.0 20.1n 1.8 40n 1.8 40.1n 0.0 60n 0.0 60.1n 1.8 80n 1.8 80.1n 0.0 100n 0.0 100.1n 1.8 120n 1.8 120.1n 0.0 140n 0.0 140.1n 1.8 160n 1.8 160.1n 0.0 180n 0.0 180.1n 1.8 200n 1.8 200.1n 0.0 220n 0.0 220.1n 0.0 240n 0.0 240.1n 0.0 260n 0.0 260.1n 0.0 280n 0.0 280.1n 1.8 300n 1.8 300.1n 0.0 320n 0.0 320.1n 1.8 340n 1.8 340.1n 1.8 360n 1.8 360.1n 1.8 380n 1.8 380.1n 1.8 400n 1.8 400.1n 0.0 420n 0.0 420.1n 1.8 440n 1.8 440.1n 0.0 460n 0.0 460.1n 0.0 480n 0.0 480.1n 0.0 500n 0.0 500.1n 0.0 520n 0.0 520.1n 1.8 540n 1.8 540.1n 0.0 560n 0.0 560.1n 1.8 580n 1.8 580.1n 1.8 600n 1.8 600.1n 1.8 620n 1.8 620.1n 1.8 640n 1.8 640.1n 0.0 660n 0.0 660.1n 1.8 680n 1.8 680.1n 0.0 700n 0.0 700.1n 0.0 720n 0.0 720.1n 0.0 740n 0.0 740.1n 0.0 760n 0.0 760.1n 1.8 780n 1.8 780.1n 0.0 800n 0.0 800.1n 1.8 820n 1.8 820.1n 1.8 840n 1.8 840.1n 1.8 860n 1.8 860.1n 1.8 880n 1.8 880.1n 0.0 900n 0.0 900.1n 1.8 920n 1.8 920.1n 0.0 940n 0.0 940.1n 0.0 960n 0.0 960.1n 0.0 980n 0.0 980.1n 0.0 1000n 0.0 1000.1n 1.8 1020n 1.8 1020.1n 0.0 1040n 0.0 1040.1n 1.8 1060n 1.8 1060.1n 1.8 1080n 1.8 1080.1n 1.8 1100n 1.8 1100.1n 1.8)"}
N -500 270 -540 270 {lab=C}
C {lab_pin.sym} -540 270 0 0 {name=l9 lab=C}
C {gnd.sym} -500 330 0 0 {name=g2 lab=0}
C {vsource.sym} -750 0 0 0 {name=VVDD value=1.8}
N -750 -30 -790 -30 {lab=VDD}
C {lab_pin.sym} -790 -30 0 0 {name=l10 lab=VDD}
C {gnd.sym} -750 30 0 0 {name=gV lab=0}
C {capa.sym} 350 150 0 0 {name=Cload m=1 value=10f}
N 350 120 310 120 {lab=Y}
C {lab_pin.sym} 310 120 0 0 {name=l11 lab=Y}
C {gnd.sym} 350 180 0 0 {name=gC lab=0}
C {code_shown.sym} 650 -300 0 0 {name=SIM only_toplevel=false value=".lib /usr/local/share/pdk/sky130A/libs.tech/ngspice/sky130.lib.spice tt
.temp 27
.control
tran 0.01n 1120n
set wr_singlescale
set wr_vecnames
wrdata XOR3_waves.txt v(A) v(B) v(C) v(Y)
meas tran a0 FIND v(A) AT=10n
meas tran b0 FIND v(B) AT=10n
meas tran c0 FIND v(C) AT=10n
meas tran y0 FIND v(Y) AT=10n
meas tran a1 FIND v(A) AT=30n
meas tran b1 FIND v(B) AT=30n
meas tran c1 FIND v(C) AT=30n
meas tran y1 FIND v(Y) AT=30n
meas tran a2 FIND v(A) AT=50n
meas tran b2 FIND v(B) AT=50n
meas tran c2 FIND v(C) AT=50n
meas tran y2 FIND v(Y) AT=50n
meas tran a3 FIND v(A) AT=70n
meas tran b3 FIND v(B) AT=70n
meas tran c3 FIND v(C) AT=70n
meas tran y3 FIND v(Y) AT=70n
meas tran a4 FIND v(A) AT=90n
meas tran b4 FIND v(B) AT=90n
meas tran c4 FIND v(C) AT=90n
meas tran y4 FIND v(Y) AT=90n
meas tran a5 FIND v(A) AT=110n
meas tran b5 FIND v(B) AT=110n
meas tran c5 FIND v(C) AT=110n
meas tran y5 FIND v(Y) AT=110n
meas tran a6 FIND v(A) AT=130n
meas tran b6 FIND v(B) AT=130n
meas tran c6 FIND v(C) AT=130n
meas tran y6 FIND v(Y) AT=130n
meas tran a7 FIND v(A) AT=150n
meas tran b7 FIND v(B) AT=150n
meas tran c7 FIND v(C) AT=150n
meas tran y7 FIND v(Y) AT=150n
if $?batchmode
else
plot v(A) v(B) v(C) v(Y)
end
.endc
.save all
"}
