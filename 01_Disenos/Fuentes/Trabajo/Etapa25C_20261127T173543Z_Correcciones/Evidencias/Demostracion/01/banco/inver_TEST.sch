v {xschem version=3.4.8RC file_version=1.3}
G {}
K {}
V {}
S {}
F {}
E {}
C {inver.sym} 0 130 0 0 {name=x1}
C {lab_pin.sym} -190 0 0 0 {name=p1 lab=input}
C {lab_pin.sym} 230 0 0 1 {name=p2 lab=out}
C {vdd.sym} 0 -140 0 0 {name=p3 lab=VDD}
C {gnd.sym} 0 140 0 0 {name=p4 lab=0}
C {vsource.sym} -400 0 0 0 {name=VDD value=1.8}
C {vdd.sym} -400 -30 0 0 {name=p5 lab=VDD}
C {gnd.sym} -400 30 0 0 {name=p6 lab=0}
C {vsource.sym} -600 0 0 0 {name=VIN value="PULSE(0 1.8 50n 0.1n 0.1n 50n 100n)"}
C {lab_pin.sym} -600 -30 0 0 {name=p7 lab=input}
C {gnd.sym} -600 30 0 0 {name=p8 lab=0}
C {capa.sym} 350 30 0 0 {name=Cload value=10f}
C {lab_pin.sym} 350 0 0 1 {name=p9 lab=out}
C {gnd.sym} 350 60 0 0 {name=p10 lab=0}
C {code.sym} -300 -350 0 0 {name=TEST only_toplevel=false value="
.lib /usr/local/share/pdk/sky130A/libs.tech/ngspice/sky130.lib.spice tt
.temp 27
.control
tran 0.05n 200n
meas tran output_high FIND v(out) AT=25n
meas tran output_low FIND v(out) AT=75n
if output_high >= 1.26
  if output_low <= 0.54
    echo INV_TRUTH_PASS
  else
    echo INV_TRUTH_FAIL
  end
else
  echo INV_TRUTH_FAIL
end
.endc
"}
