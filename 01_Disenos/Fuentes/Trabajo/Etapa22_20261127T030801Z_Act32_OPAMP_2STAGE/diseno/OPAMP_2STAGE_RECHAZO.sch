v {xschem version=3.4.8RC file_version=1.2}
G {}
K {}
V {}
S {}
E {}
T {CMRR y PSRR de lazo abierto a punto DC congelado} 0 -110 0 0 0.4 0.4 {}
T {IREF = 4 µA y CL = 100 fF externas al integrado} 0 -78 0 0 0.25 0.25 {}
C {OPAMP_2STAGE.sym} 420 65 0 0 {name=XDUT}
C {lab_pin.sym} 280 35 0 0 {name=l0 lab=VINP}
C {lab_pin.sym} 280 95 0 0 {name=l1 lab=VINN}
C {lab_pin.sym} 560 65 0 1 {name=l2 lab=VOUT}
C {lab_pin.sym} 420 -45 0 0 {name=l3 lab=VDD}
C {lab_pin.sym} 420 175 0 0 {name=l4 lab=0}
C {lab_pin.sym} 280 65 0 0 {name=l5 lab=IREF}
C {vsource.sym} 90 60 0 0 {name=VDD value="DC 1.8 AC 0"}
C {lab_pin.sym} 90 30 0 1 {name=lVDD0 lab=VDD}
C {lab_pin.sym} 90 90 0 1 {name=lVDD1 lab=0}
C {isource.sym} 90 175 0 0 {name=IREF value="4u"}
C {lab_pin.sym} 90 145 0 1 {name=lIREF0 lab=VDD}
C {lab_pin.sym} 90 205 0 1 {name=lIREF1 lab=IREF}
C {capa.sym} 680 65 0 0 {name=CL value="100f" m=1}
C {lab_pin.sym} 680 35 0 1 {name=lCL0 lab=VOUT}
C {lab_pin.sym} 680 95 0 1 {name=lCL1 lab=0}
C {vsource.sym} 100 296 0 0 {name=VCM value="DC 1.0297313671016 AC 1"}
C {lab_pin.sym} 100 266 0 1 {name=lVCM0 lab=CM}
C {lab_pin.sym} 100 326 0 1 {name=lVCM1 lab=0}
C {vsource.sym} 310 296 0 0 {name=VDIFF value="DC 0.0005372657968"}
C {lab_pin.sym} 310 266 0 1 {name=lVDIFF0 lab=DIFF}
C {lab_pin.sym} 310 326 0 1 {name=lVDIFF1 lab=0}
C {vcvs.sym} 510 296 0 0 {name=EP value="0.5"}
C {lab_pin.sym} 510 266 0 1 {name=lEP0 lab=VINP}
C {lab_pin.sym} 510 326 0 1 {name=lEP1 lab=CM}
C {lab_pin.sym} 470 276 0 0 {name=lEP2 lab=DIFF}
C {lab_pin.sym} 470 316 0 0 {name=lEP3 lab=0}
C {vcvs.sym} 710 296 0 0 {name=EN value="-0.5"}
C {lab_pin.sym} 710 266 0 1 {name=lEN0 lab=VINN}
C {lab_pin.sym} 710 326 0 1 {name=lEN1 lab=CM}
C {lab_pin.sym} 670 276 0 0 {name=lEN2 lab=DIFF}
C {lab_pin.sym} 670 316 0 0 {name=lEN3 lab=0}
C {code_shown.sym} 0 390 0 0 {name=BANCO only_toplevel=true value=".lib /usr/local/share/pdk/sky130A/libs.tech/ngspice/sky130.lib.spice tt
.temp 27
.options klu reltol=1e-6 abstol=1e-15 vntol=1e-9
.control
set wr_singlescale
set wr_vecnames
set numdgt=12
op
ac dec 100 1 10G
wrdata modo_comun.tsv v(vout)
write modo_comun.raw v(vout)
alter @vcm[acmag]=0
alter @vdd[acmag]=1
ac dec 100 1 10G
wrdata psrr.tsv v(vout)
write rechazo.raw all
quit
.endc"}

T {Ondas de la simulación · Actividad 32} 0 754 0 0 0.5 0.5 {layer=4}
C {devices/launcher.sym} 625 770 0 0 {name=etapa27_load descr="LOAD WAVES" tclcommand="xschem raw_clear; xschem redraw"}
T {AC · Excitación en modo común · Hz / dB} 0 813 0 0 0.31 0.31 {layer=4}
B 2 0 840 660 1085 {flags=graph
y1=-70
y2=26
ypos1=-70
ypos2=26
x1=0
x2=10
divx=10
divy=5
subdivx=1
subdivy=1
unitx=1
unity=1
dataset=-1
logx=1
logy=0
linewidth_mult=1.5
legendmag=1.2
digital=0
color="4"
node="\\"dB(vout); vout db20()\\""
rawfile=$netlist_dir/latest/modo_comun.raw
sim_type=ac
autoload=1}
T {AC · Excitación de alimentación · Hz / dB} 725 813 0 0 0.31 0.31 {layer=4}
B 2 725 840 1385 1085 {flags=graph
y1=-10
y2=28
ypos1=-10
ypos2=28
x1=0
x2=10
divx=10
divy=5
subdivx=1
subdivy=1
unitx=1
unity=1
dataset=-1
logx=1
logy=0
linewidth_mult=1.5
legendmag=1.2
digital=0
color="6"
node="\\"dB(vout); vout db20()\\""
rawfile=$netlist_dir/latest/rechazo.raw
sim_type=ac
autoload=1}
