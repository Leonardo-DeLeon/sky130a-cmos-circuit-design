v {xschem version=3.4.8RC file_version=1.3}
G {}
K {}
V {}
S {}
F {}
E {}
N 30 -80 30 -30 {lab=vdd}
N 30 30 30 100 {lab=gnd}
N 30 0 50 0 {lab=gnd}
N 50 0 50 40 {lab=gnd}
N 30 40 50 40 {lab=gnd}
N -90 -0 -10 0 {lab=input}
N 30 -40 210 -40 {lab=vdd}
N 160 -40 160 -0 {lab=vdd}
N 30 60 160 60 {lab=gnd}
N 140 30 140 60 {lab=gnd}
C {sky130_fd_pr/nfet_01v8.sym} 10 0 0 0 {name=M1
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
C {ipin.sym} -90 0 0 0 {name=input lab=input}
C {ipin.sym} 30 100 3 0 {name=gnd lab=gnd}
C {ipin.sym} 30 -80 1 0 {name=vdd lab=vdd}
C {sky130_fd_pr/res_xhigh_po_0p35.sym} 160 30 0 0 {name=R1
L=0.35
model=res_xhigh_po_0p35
spiceprefix=X
mult=1}
C {opin.sym} 210 -40 0 0 {name=out lab=out}
C {code.sym} -310 0 0 0 {name=spice1 only_toplevel=false value=blabla}
