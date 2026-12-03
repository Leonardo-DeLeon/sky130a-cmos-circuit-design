v {xschem version=3.4.8RC file_version=1.3}
G {}
K {}
V {}
S {}
F {}
E {}
N 100 -210 200 -210 {lab=VDD}
N -590 -110 -540 -110 {lab=GND}
N -240 -110 -210 -110 {lab=GND}
N 100 130 200 130 {lab=VDD}
N -700 -110 -630 -110 {lab=A}
N -660 -210 -660 -110 {lab=A}
N -450 -110 -450 20 {lab=B}
N -700 20 -450 20 {lab=B}
N 100 20 200 20 {lab=VDD}
N -450 20 60 20 {lab=B}
N -700 130 60 130 {lab=C}
N -280 -110 -280 130 {lab=C}
N -700 240 60 240 {lab=D}
N 100 240 200 240 {lab=VDD}
N 100 -310 100 -240 {lab=VDD}
N -660 -210 60 -210 {lab=A}
N 100 -180 100 -10 {lab=#net1}
N 100 50 100 100 {lab=#net2}
N 100 160 100 210 {lab=#net3}
N 100 270 100 300 {lab=Z}
N 30 300 100 300 {lab=Z}
N 30 -180 30 300 {lab=Z}
N -590 -180 30 -180 {lab=Z}
N -90 -180 -90 -140 {lab=Z}
N -240 -180 -240 -140 {lab=Z}
N -410 -180 -410 -140 {lab=Z}
N -590 -180 -590 -140 {lab=Z}
N 30 -80 220 -80 {lab=Z}
N -90 -80 -90 -30 {lab=GND}
N -590 -30 -60 -30 {lab=GND}
N -590 -80 -590 -30 {lab=GND}
N -410 -80 -410 -30 {lab=GND}
N -240 -80 -240 -30 {lab=GND}
N -130 -110 -130 240 {lab=D}
N -90 -110 -50 -110 {lab=GND}
N -410 -110 -360 -110 {lab=GND}
C {sky130_fd_pr/nfet_01v8.sym} -610 -110 0 0 {name=M1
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
C {sky130_fd_pr/nfet_01v8.sym} -430 -110 0 0 {name=M2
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
C {sky130_fd_pr/pfet_01v8.sym} 80 20 0 0 {name=M3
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
C {sky130_fd_pr/pfet_01v8.sym} 80 -210 0 0 {name=M4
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
C {vdd.sym} 190 -210 1 0 {name=l3 lab=VDD}
C {ipin.sym} -700 -110 0 0 {name=p2 lab=A}
C {ipin.sym} -700 20 0 0 {name=p3 lab=B
}
C {vdd.sym} 200 20 1 0 {name=l4 lab=VDD}
C {lab_pin.sym} -360 -110 0 0 {name=l5 lab=GND}
C {lab_pin.sym} -540 -110 0 0 {name=l6 lab=GND}
C {opin.sym} 220 -80 0 0 {name=p4 lab=Z}
C {sky130_fd_pr/pfet_01v8.sym} 80 130 0 0 {name=M5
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
C {sky130_fd_pr/nfet_01v8.sym} -260 -110 0 0 {name=M6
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
C {ipin.sym} -700 130 0 0 {name=p6 lab=C}
C {lab_pin.sym} -210 -110 0 0 {name=l1 lab=GND}
C {vdd.sym} 200 130 1 0 {name=l2 lab=VDD}
C {iopin.sym} 100 -310 0 0 {name=p1 lab=VDD}
C {iopin.sym} -60 -30 0 0 {name=p5 lab=GND}
C {sky130_fd_pr/pfet_01v8.sym} 80 240 0 0 {name=M7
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
C {vdd.sym} 200 240 1 0 {name=l7 lab=VDD}
C {sky130_fd_pr/nfet_01v8.sym} -110 -110 0 0 {name=M8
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
C {ipin.sym} -700 240 0 0 {name=p7 lab=D}
C {lab_pin.sym} -50 -110 0 0 {name=l8 lab=GND}
