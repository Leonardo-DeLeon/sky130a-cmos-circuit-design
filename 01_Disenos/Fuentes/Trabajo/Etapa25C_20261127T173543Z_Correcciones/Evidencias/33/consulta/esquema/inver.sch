v {xschem version=3.4.8RC file_version=1.3}
G {}
K {}
V {}
S {}
F {}
E {}
N 30 30 30 100 {lab=GND}
N 30 0 50 0 {lab=GND}
N 50 0 50 40 {lab=GND}
N 30 40 50 40 {lab=GND}
N -90 -0 -10 0 {lab=input}
N 30 -50 30 -30 {lab=out}
N 30 -180 30 -130 {lab=VDD}
N 30 -70 30 -50 {lab=out}
N 30 -100 80 -100 {lab=VDD}
N -50 -100 -10 -100 {lab=input}
N -50 -100 -50 -0 {lab=input}
N 30 -50 200 -50 {lab=out}
C {sky130_fd_pr/nfet_01v8.sym} 10 0 0 0 {name=M1
W=0.42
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
C {opin.sym} 200 -50 0 0 {name=out lab=out}
C {iopin.sym} 30 -180 0 0 {name=p1 lab=VDD}
C {iopin.sym} 30 100 0 0 {name=p2 lab=GND}
C {sky130_fd_pr/pfet_01v8.sym} 10 -100 0 0 {name=M2
W=0.42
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
C {lab_pin.sym} 80 -100 0 0 {name=l1 lab=VDD}
