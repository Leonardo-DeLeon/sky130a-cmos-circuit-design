v {xschem version=3.4.8RC file_version=1.3}
G {}
K {}
V {}
S {}
F {}
E {}
N -270 -70 -270 -40 {lab=Vin1}
N -270 20 -270 50 {lab=0}
N 20 -70 20 -50 {lab=#net1}
N 20 -70 180 -70 {lab=#net1}
N 180 -70 180 -30 {lab=#net1}
N 20 10 20 40 {lab=Vout1}
N 20 100 20 120 {lab=#net2}
N 20 120 180 120 {lab=#net2}
N 180 30 180 120 {lab=#net2}
N -50 30 20 30 {lab=Vout1}
N -70 30 -50 30 {lab=Vout1}
N 20 70 100 70 {lab=0}
N -60 70 -20 70 {lab=Vin1}
N 20 180 20 200 {lab=#net3}
N 20 180 180 180 {lab=#net3}
N 180 180 180 220 {lab=#net3}
N 20 260 20 290 {lab=Vout2}
N 20 350 20 370 {lab=#net4}
N 20 370 180 370 {lab=#net4}
N 180 280 180 370 {lab=#net4}
N -50 280 20 280 {lab=Vout2}
N -70 280 -50 280 {lab=Vout2}
N -70 230 -20 230 {lab=Vin1}
N 20 230 100 230 {lab=VDD}
N 20 -300 20 -280 {lab=#net5}
N 20 -300 180 -300 {lab=#net5}
N 180 -300 180 -260 {lab=#net5}
N 20 -220 20 -190 {lab=Vdiv}
N 20 -130 20 -110 {lab=#net6}
N 20 -110 180 -110 {lab=#net6}
N 180 -200 180 -110 {lab=#net6}
N -50 -200 20 -200 {lab=Vdiv}
N -70 -200 -50 -200 {lab=Vdiv}
C {sky130_fd_pr/nfet_01v8.sym} 0 70 0 0 {name=M1
W=1
L=0.15
nf=1 
mult=1
ad="expr('int((@nf + 1)/2) * @W / @nf * 0.29')"
pd="expr('2*int((@nf + 1)/2) * (@W / @nf + 0.29)')"
as="expr('int((@nf + 2)/2) * @W / @nf * 0.29')"
ps="expr('2*int((@nf + 2)/2) * (@W / @nf + 0.29)')"
nrd="expr('0.29 / @W ')" nrs="expr('0.29 / @W ')"
sa=0 sb=0 sd=0
model=nfet_01v8
spiceprefix=X
}
C {vsource.sym} 180 0 0 0 {name=V1 value=1.8 savecurrent=false}
C {vsource.sym} -270 -10 0 0 {name=V2 value=0 savecurrent=false}
C {lab_pin.sym} -270 -70 0 0 {name=Vin1 sig_type=std_logic lab=Vin1}
C {gnd.sym} -270 50 0 0 {name=l1 lab=0}
C {res.sym} 20 -20 0 0 {name=R1
value=1k
footprint=1206
device=resistor
m=1}
C {lab_pin.sym} -70 30 0 0 {name=Vout1 sig_type=std_logic lab=Vout1}
C {gnd.sym} 100 70 0 0 {name=l2 lab=0}
C {lab_pin.sym} -60 70 0 0 {name=Vin2 sig_type=std_logic lab=Vin1}
C {vsource.sym} 180 250 0 0 {name=V4 value=1.8 savecurrent=false}
C {lab_pin.sym} -70 280 0 0 {name=Vout2 sig_type=std_logic lab=Vout2
}
C {lab_pin.sym} -70 230 0 0 {name=Vin3 sig_type=std_logic lab=Vin1}
C {sky130_fd_pr/pfet_01v8.sym} 0 230 0 0 {name=M2
W=1
L=0.15
nf=1
mult=1
ad="expr('int((@nf + 1)/2) * @W / @nf * 0.29')"
pd="expr('2*int((@nf + 1)/2) * (@W / @nf + 0.29)')"
as="expr('int((@nf + 2)/2) * @W / @nf * 0.29')"
ps="expr('2*int((@nf + 2)/2) * (@W / @nf + 0.29)')"
nrd="expr('0.29 / @W ')" nrs="expr('0.29 / @W ')"
sa=0 sb=0 sd=0
model=pfet_01v8
spiceprefix=X
}
C {vdd.sym} 100 230 0 0 {name=l4 lab=VDD}
C {res.sym} 20 320 0 0 {name=R2
value=1k
footprint=1206
device=resistor
m=1}
C {vsource.sym} 180 -230 0 0 {name=V3 value=1.8 savecurrent=false}
C {lab_pin.sym} -70 -200 0 0 {name=Vdiv sig_type=std_logic lab=Vdiv
}
C {res.sym} 20 -160 0 0 {name=R3
value=1k
footprint=1206
device=resistor
m=1}
C {res.sym} 20 -250 0 0 {name=R4
value=1k
footprint=1206
device=resistor
m=1}
C {code.sym} 350 -110 0 0 {name=spice1 only_toplevel=false value="

.lib /usr/local/share/pdk/sky130A/libs.tech/ngspice/sky130.lib.spice tt

.control
	dc V2 0 1.8 0.01
	plot Vout2
	plot Vout1
	plot Vdiv
	plot Vin1
.endc

.saveall

"}
