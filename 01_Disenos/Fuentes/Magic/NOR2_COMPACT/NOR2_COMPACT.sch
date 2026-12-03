v {xschem version=3.4.8RC file_version=1.3}
G {}
K {}
V {}
S {}
F {}
E {}
N 90 -310 90 -240 {lab=VDD}
N 90 -180 90 -130 {lab=#net1}
N 180 -40 180 -20 {lab=z}
N 90 -40 180 -40 {lab=z}
N 90 -70 90 -40 {lab=z}
N -10 -40 90 -40 {lab=z}
N -10 -40 -10 -20 {lab=z}
N 180 -40 270 -40 {lab=z}
N 90 -210 190 -210 {lab=VDD}
N 90 -100 190 -100 {lab=VDD}
N 180 10 230 10 {lab=GND}
N -10 10 40 10 {lab=GND}
N -160 -210 50 -210 {lab=A}
N -160 -210 -160 10 {lab=A}
N -160 10 -50 10 {lab=A}
N -240 -110 -160 -110 {lab=A}
N 140 10 140 110 {lab=B}
N -100 110 140 110 {lab=B}
N -100 -100 -100 110 {lab=B}
N -100 -100 50 -100 {lab=B}
N -240 40 -100 40 {lab=B}
N -10 40 -10 170 {lab=GND}
N 180 40 180 140 {lab=GND}
N -10 140 180 140 {lab=GND}
C {sky130_fd_pr/nfet_01v8.sym} -30 10 0 0 {name=M1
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
C {sky130_fd_pr/nfet_01v8.sym} 160 10 0 0 {name=M2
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
C {sky130_fd_pr/pfet_01v8.sym} 70 -100 0 0 {name=M3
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
C {sky130_fd_pr/pfet_01v8.sym} 70 -210 0 0 {name=M4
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
C {vdd.sym} 190 -210 1 0 {name=l3 lab=VDD}
C {ipin.sym} -240 -110 0 0 {name=p2 lab=A}
C {ipin.sym} -240 40 0 0 {name=p3 lab=B
}
C {vdd.sym} 190 -100 1 0 {name=l4 lab=VDD}
C {lab_pin.sym} 230 10 0 0 {name=l5 lab=GND}
C {lab_pin.sym} 40 10 0 0 {name=l6 lab=GND}
C {opin.sym} 270 -40 0 0 {name=p4 lab=Z}
C {ipin.sym} 90 -310 0 0 {name=p1 lab=VDD}
C {ipin.sym} -10 170 0 0 {name=p5 lab=GND}
