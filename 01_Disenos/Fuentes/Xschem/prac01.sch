v {xschem version=3.4.8RC file_version=1.3}
G {}
K {}
V {}
S {}
F {}
E {}
N -160 -50 -130 -50 {lab=Vin}
N -160 -50 -160 40 {lab=Vin}
N -160 40 -130 40 {lab=Vin}
N -200 -10 -160 -10 {lab=Vin}
N -90 -20 -90 10 {lab=Vout}
N -90 -10 -10 -10 {lab=Vout}
N -90 40 -50 40 {lab=0}
N -90 -50 -50 -50 {lab=VDD}
C {code.sym} 120 -20 0 0 {name=SPICE only_toplevel=false value="
.lib /usr/local/share/pdk/sky130A/libs.tech/ngspice/sky130.lib.spice tt

.control
	dc Vin 0 1.8 0.01
	
.endc

.saveall

"}
C {vsource.sym} -350 -110 0 0 {name=VDD value=1.8 savecurrent=false}
C {sky130_fd_pr/nfet_01v8.sym} -110 40 0 0 {name=M1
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
C {sky130_fd_pr/pfet_01v8.sym} -110 -50 0 0 {name=M2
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
C {lab_pin.sym} -200 -10 0 0 {name=p1 sig_type=std_logic lab=Vin}
C {lab_pin.sym} -10 -10 2 0 {name=p2 sig_type=std_logic lab=Vout}
C {gnd.sym} -90 70 0 0 {name=l1 lab=0}
C {gnd.sym} -350 -80 0 0 {name=l2 lab=0}
C {vdd.sym} -350 -140 0 0 {name=l3 lab=VDD}
C {vsource.sym} -350 60 0 0 {name=Vin value=0 savecurrent=false}
C {gnd.sym} -350 90 0 0 {name=l4 lab=0}
C {lab_pin.sym} -350 30 0 0 {name=p3 sig_type=std_logic lab=Vin}
C {vdd.sym} -90 -80 0 0 {name=l5 lab=VDD}
C {gnd.sym} -50 40 0 0 {name=l6 lab=0}
C {vdd.sym} -50 -50 0 0 {name=l7 lab=VDD}
