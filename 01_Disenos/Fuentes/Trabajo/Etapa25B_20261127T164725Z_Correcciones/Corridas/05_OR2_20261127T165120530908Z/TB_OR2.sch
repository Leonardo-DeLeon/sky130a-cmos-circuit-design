v {xschem version=3.4.8RC file_version=1.3}
G {}
K {}
V {}
S {}
F {}
E {}
T {Actividad 5  |  OR2} -640 -380 0 0 0.55 0.55 {}
T {Y = A OR B  |  TT, 1.8 V, 27 °C, 10 fF por salida} -640 -333 0 0 0.28 0.28 {}
T {Estímulos editables en cada fuente} -640 -275 0 0 0.25 0.25 {}
T {DUT definitivo} -40 -275 0 0 0.25 0.25 {}
T {Cargas de salida} 410 -275 0 0 0.25 0.25 {}
C {OR2.sym} 0 0 0 0 {name=xDUT}
N -120 -20 -165 -20 {}
C {lab_pin.sym} -165 -20 0 0 {name=l_dut_A lab=A}
N -120 20 -165 20 {}
C {lab_pin.sym} -165 20 0 0 {name=l_dut_B lab=B}
N 120 0 165 0 {}
C {lab_pin.sym} 165 0 0 1 {name=l_dut_Y lab=Y}
N 0 -100 0 -120 {}
C {lab_pin.sym} 0 -120 0 1 {name=l_dut_vdd lab=VDD}
N 0 100 0 120 {}
C {gnd.sym} 0 120 0 0 {name=g_dut lab=0}
C {vsource.sym} -590 -160 0 0 {name=VVDD value=1.8 savecurrent=false}
N -590 -190 -590 -209 {}
C {lab_pin.sym} -590 -209 0 0 {name=l_src_VDD lab=VDD}
C {gnd.sym} -590 -130 0 0 {name=g_src_VDD lab=0}
C {fuente_estímulo.sym} -590 -36 0 0 {name=VA value="DC 0 PWL(0 0 40n 0 40.1n 1.8 80n 1.8 80.1n 0 100n 0)" etiqueta="PWL · A" savecurrent=false}
N -590 -66 -590 -85 {}
C {lab_pin.sym} -590 -85 0 0 {name=l_src_A lab=A}
C {gnd.sym} -590 -6 0 0 {name=g_src_A lab=0}
C {fuente_estímulo.sym} -590 88 0 0 {name=VB value="DC 0 PWL(0 0 20n 0 20.1n 1.8 60n 1.8 60.1n 0 100n 0)" etiqueta="PWL · B" savecurrent=false}
N -590 58 -590 39 {}
C {lab_pin.sym} -590 39 0 0 {name=l_src_B lab=B}
C {gnd.sym} -590 118 0 0 {name=g_src_B lab=0}
C {capa.sym} 440 -155 0 0 {name=C_Y value=10f m=1}
N 440 -185 440 -204 {}
C {lab_pin.sym} 440 -204 0 0 {name=l_load_Y lab=Y}
C {gnd.sym} 440 -125 0 0 {name=g_load_Y lab=0}
T {Modelo TT, temperatura y análisis transitorio} -640 292 0 0 0.25 0.25 {}
C {code.sym} -635 373 0 0 {name=SIM only_toplevel=true value=".lib /usr/local/share/pdk/sky130A/libs.tech/ngspice/sky130.lib.spice tt
.temp 27
.tran 10p 100n
.save v(A) v(B) v(Y) v(VDD) i(VVDD)
"}
T {.tran 10p 100n} -490 376 0 0 0.22 0.22 {}
