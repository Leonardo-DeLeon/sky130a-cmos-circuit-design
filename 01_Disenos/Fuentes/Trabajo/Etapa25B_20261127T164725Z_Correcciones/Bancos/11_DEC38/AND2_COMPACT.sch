v {xschem version=3.4.8RC file_version=1.3}
G {}
K {}
V {}
S {}
F {}
E {}
C {sky130_fd_pr/pfet_01v8.sym} -20 0 0 0 {name=M1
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
C {lab_pin.sym} 0 -30 0 0 {name=l0_0 lab=VDD}
C {lab_pin.sym} 0 30 0 0 {name=l0_1 lab=X}
C {lab_pin.sym} -40 0 0 0 {name=l0_2 lab=A}
C {lab_pin.sym} 0 0 0 0 {name=l0_3 lab=VDD}
C {sky130_fd_pr/pfet_01v8.sym} 220 0 0 0 {name=M2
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
C {lab_pin.sym} 240 -30 0 0 {name=l1_0 lab=VDD}
C {lab_pin.sym} 240 30 0 0 {name=l1_1 lab=X}
C {lab_pin.sym} 200 0 0 0 {name=l1_2 lab=B}
C {lab_pin.sym} 240 0 0 0 {name=l1_3 lab=VDD}
C {sky130_fd_pr/pfet_01v8.sym} 460 0 0 0 {name=M3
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
C {lab_pin.sym} 480 -30 0 0 {name=l2_0 lab=VDD}
C {lab_pin.sym} 480 30 0 0 {name=l2_1 lab=Z}
C {lab_pin.sym} 440 0 0 0 {name=l2_2 lab=X}
C {lab_pin.sym} 480 0 0 0 {name=l2_3 lab=VDD}
C {sky130_fd_pr/nfet_01v8.sym} -20 220 0 0 {name=M4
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
C {lab_pin.sym} 0 190 0 0 {name=l3_0 lab=X}
C {lab_pin.sym} 0 250 0 0 {name=l3_1 lab=N}
C {lab_pin.sym} -40 220 0 0 {name=l3_2 lab=A}
C {lab_pin.sym} 0 220 0 0 {name=l3_3 lab=GND}
C {sky130_fd_pr/nfet_01v8.sym} 220 220 0 0 {name=M5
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
C {lab_pin.sym} 240 190 0 0 {name=l4_0 lab=N}
C {lab_pin.sym} 240 250 0 0 {name=l4_1 lab=GND}
C {lab_pin.sym} 200 220 0 0 {name=l4_2 lab=B}
C {lab_pin.sym} 240 220 0 0 {name=l4_3 lab=GND}
C {sky130_fd_pr/nfet_01v8.sym} 460 220 0 0 {name=M6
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
C {lab_pin.sym} 480 190 0 0 {name=l5_0 lab=Z}
C {lab_pin.sym} 480 250 0 0 {name=l5_1 lab=GND}
C {lab_pin.sym} 440 220 0 0 {name=l5_2 lab=X}
C {lab_pin.sym} 480 220 0 0 {name=l5_3 lab=GND}
C {ipin.sym} 0 -150 0 0 {name=p1 lab=A}
C {ipin.sym} 120 -150 0 0 {name=p2 lab=B}
C {opin.sym} 240 -150 0 0 {name=p3 lab=Z}
C {ipin.sym} 360 -150 0 0 {name=p4 lab=VDD}
C {ipin.sym} 480 -150 0 0 {name=p5 lab=GND}
