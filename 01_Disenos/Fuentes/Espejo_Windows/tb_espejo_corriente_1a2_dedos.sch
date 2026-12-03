v {xschem version=3.4.8RC file_version=1.2}
G {}
K {}
V {}
S {}
E {}
T {Banco de pruebas | 1.8 V | IREF=20 uA | VOUT=0.9 V} 100 40 0 0 0.4 0.4 {}
C {espejo_corriente_1a2_dedos.sym} 500 300 0 0 {name=XDUT}
N 400 300 280 300 {}
N 280 300 280 230 {}
N 600 300 760 300 {}
N 760 300 760 330 {}
C {devices/isource.sym} 280 200 0 0 {name=IREF value=20u}
N 280 170 280 120 {}
C {devices/lab_pin.sym} 280 120 0 0 {name=l1 sig_type=std_logic lab=VDD}
C {devices/vsource.sym} 760 360 0 0 {name=VOUT value=0.9}
N 760 390 760 460 {}
C {devices/lab_pin.sym} 760 460 0 0 {name=l2 sig_type=std_logic lab=0}
N 500 370 500 460 {}
C {devices/lab_pin.sym} 500 460 0 0 {name=l3 sig_type=std_logic lab=0}
C {devices/lab_pin.sym} 280 300 0 0 {name=l4 sig_type=std_logic lab=IREF}
C {devices/lab_pin.sym} 760 300 0 0 {name=l5 sig_type=std_logic lab=ID2}
C {devices/vsource.sym} 120 200 0 0 {name=VDD value=1.8}
N 120 170 120 120 {}
C {devices/lab_pin.sym} 120 120 0 0 {name=l6 sig_type=std_logic lab=VDD}
N 120 230 120 300 {}
C {devices/lab_pin.sym} 120 300 0 0 {name=l7 sig_type=std_logic lab=0}
C {devices/code_shown.sym} 100 540 0 0 {name=MODELOS only_toplevel=false value=".lib /usr/local/share/pdk/sky130A/libs.tech/ngspice/sky130.lib.spice tt
.temp 27"}
C {devices/code_shown.sym} 100 650 0 0 {name=SIM only_toplevel=false value=".control
op
let iout=-i(VOUT)
print v(IREF) v(ID2) iout
dc VOUT 0 1.8 0.005
let iout=-i(VOUT)
set wr_singlescale
set wr_vecnames
wrdata resultados/tb_interactivo_dc.txt v(IREF) iout
if $?batchmode
else
plot iout
end
.endc"}
