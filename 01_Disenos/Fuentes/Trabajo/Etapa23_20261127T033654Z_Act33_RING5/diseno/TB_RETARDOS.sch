v {xschem version=3.4.8RC file_version=1.3}
G {}
K {}
V {}
S {}
F {}
E {}
T {Retardos · Inversor con carga de la siguiente etapa} 0 -200 0 0 0.46 0.46 {}
C {inver.sym} 440 0 0 0 {name=xdut}
C {lab_pin.sym} 320 0 0 0 {name=lVIN_320_0 lab=VIN}
C {lab_pin.sym} 440 -100 0 0 {name=lVDD_440_-100 lab=VDD}
C {lab_pin.sym} 440 100 0 0 {name=l0_440_100 lab=0}
C {lab_pin.sym} 560 0 0 1 {name=lVDRV_560_0 lab=VDRV}
C {inver.sym} 800 0 0 0 {name=xrec}
C {lab_pin.sym} 680 0 0 0 {name=lVGATE_680_0 lab=VGATE}
C {lab_pin.sym} 800 -100 0 0 {name=lVDD_800_-100 lab=VDD}
C {lab_pin.sym} 800 100 0 0 {name=l0_800_100 lab=0}
C {lab_pin.sym} 920 0 0 1 {name=lVRX_920_0 lab=VRX}
C {vsource.sym} 620 -120 0 0 {name=VQ value=0}
C {lab_pin.sym} 620 -150 0 0 {name=lVDRV_620_-150 lab=VDRV}
C {lab_pin.sym} 620 -90 0 0 {name=lVGATE_620_-90 lab=VGATE}
C {inver.sym} 1160 0 0 0 {name=xterm}
C {lab_pin.sym} 1040 0 0 0 {name=lVRX_1040_0 lab=VRX}
C {lab_pin.sym} 1160 -100 0 0 {name=lVDD_1160_-100 lab=VDD}
C {lab_pin.sym} 1160 100 0 0 {name=l0_1160_100 lab=0}
C {lab_pin.sym} 1280 0 0 1 {name=lVTERM_1280_0 lab=VTERM}
C {vsource.sym} 30 0 0 0 {name=VIN value="PULSE(0 1.8 2n 70p 70p 1n 2.2n)"}
C {lab_pin.sym} 30 -30 0 0 {name=lVIN_30_-30 lab=VIN}
C {lab_pin.sym} 30 30 0 0 {name=l0_30_30 lab=0}
C {vsource.sym} 30 140 0 0 {name=VVDD value=1.8}
C {lab_pin.sym} 30 110 0 0 {name=lVDD_30_110 lab=VDD}
C {lab_pin.sym} 30 170 0 0 {name=l0_30_170 lab=0}
C {code_shown.sym} 350 155 0 0 {name=SIM only_toplevel=true value=".lib /usr/local/share/pdk/sky130A/libs.tech/ngspice/sky130.lib.spice tt
.temp 27
.options reltol=1e-5 abstol=1e-13 vntol=1e-7 plotwinsize=0 method=trap
.save v(VIN) v(VDRV) v(VGATE) v(VRX) v(VTERM) i(VQ)
.tran 2p 14n 0 2p"}

T {Ondas de la simulación · Actividad 33} 0 464 0 0 0.5 0.5 {layer=4}
C {devices/launcher.sym} 625 480 0 0 {name=etapa27_load descr="LOAD WAVES" tclcommand="xschem raw_clear; xschem redraw"}
T {Transitorio · Entrada y excitación · Tiempo (s) / Tensión (V)} 0 523 0 0 0.31 0.31 {layer=4}
B 2 0 550 660 795 {flags=graph
y1=-0.3
y2=2.2
ypos1=-0.3
ypos2=2.2
x1=0
x2=1.4e-08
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
color="4 6 15"
node="vin
vdrv
vgate"
rawfile=$netlist_dir/latest/TB_RETARDOS.raw
sim_type=tran
autoload=1}
T {Transitorio · Recepción y salida · Tiempo (s) / Tensión (V)} 725 523 0 0 0.31 0.31 {layer=4}
B 2 725 550 1385 795 {flags=graph
y1=-0.3
y2=2.2
ypos1=-0.3
ypos2=2.2
x1=0
x2=1.4e-08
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
color="6 15"
node="vrx
vterm"
rawfile=$netlist_dir/latest/TB_RETARDOS.raw
sim_type=tran
autoload=1}
