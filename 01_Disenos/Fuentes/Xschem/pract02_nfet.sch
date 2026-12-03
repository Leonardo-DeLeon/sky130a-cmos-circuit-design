v {xschem version=3.4.8RC file_version=1.3}
G {}
K {}
V {}
S {}
F {}
E {}
N 10 -30 10 10 {lab=#net1}
N 10 -30 170 -30 {lab=#net1}
N 170 -30 170 10 {lab=#net1}
N -130 40 -130 50 {lab=#net2}
N -130 40 -30 40 {lab=#net2}
N -130 110 -130 140 {lab=0}
N -130 140 170 140 {lab=0}
N 170 70 170 140 {lab=0}
N 10 70 10 140 {lab=0}
N 10 40 30 40 {lab=0}
N 30 40 30 80 {lab=0}
N 10 80 30 80 {lab=0}
C {sky130_fd_pr/nfet_01v8.sym} -10 40 0 0 {name=M1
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
C {vsource.sym} -130 80 0 0 {name=V3 value=0 savecurrent=false}
C {vsource.sym} 170 40 0 0 {name=V4 value=0.9 savecurrent=false}
C {gnd.sym} 10 140 0 0 {name=l1 lab=0}
C {code.sym} 310 0 0 0 {name=spice1 only_toplevel=false value="
.lib /usr/local/share/pdk/sky130A/libs.tech/ngspice/sky130.lib.spice tt

.control
	dc V3 0 3 0.01
	plot -i(V4)
.endc

.save all

"}
