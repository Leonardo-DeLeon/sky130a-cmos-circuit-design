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
write inver_TEST.raw v(input) v(out)
quit
.endc
"}

T {Ondas de la simulación · Actividad 01} -500 434 0 0 0.5 0.5 {layer=4}
C {devices/launcher.sym} 125 450 0 0 {name=etapa27_load descr="LOAD WAVES" tclcommand="xschem raw_clear; xschem redraw"}
T {Transitorio · Entradas · Tiempo (s) / Tensión (V)} -500 493 0 0 0.31 0.31 {layer=4}
B 2 -500 520 160 765 {flags=graph
y1=-0.15
y2=1.95
ypos1=-0.15
ypos2=1.95
x1=0
x2=2e-07
divx=5
divy=5
subdivx=1
subdivy=1
unitx=1
unity=1
dataset=-1
logx=0
logy=0
linewidth_mult=1.5
legendmag=1.2
digital=0
color="4"
node="input"
rawfile=$netlist_dir/latest/inver_TEST.raw
sim_type=tran
autoload=1}
T {Transitorio · Salidas · Tiempo (s) / Tensión (V)} 225 493 0 0 0.31 0.31 {layer=4}
B 2 225 520 885 765 {flags=graph
y1=-0.15
y2=1.95
ypos1=-0.15
ypos2=1.95
x1=0
x2=2e-07
divx=5
divy=5
subdivx=1
subdivy=1
unitx=1
unity=1
dataset=-1
logx=0
logy=0
linewidth_mult=1.5
legendmag=1.2
digital=0
color="6"
node="out"
rawfile=$netlist_dir/latest/inver_TEST.raw
sim_type=tran
autoload=1}
