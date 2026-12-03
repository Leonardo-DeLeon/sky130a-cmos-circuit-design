v {xschem version=3.4.8RC file_version=1.3}
G {}
K {}
V {}
S {}
F {}
E {}
N -110 -60 -110 -40 {lab=Y}
N -110 20 -110 70 {lab=#net1}
N -110 -180 -110 -150 {lab=VDD}
N -300 -180 -110 -180 {lab=VDD}
N -300 -180 -300 -150 {lab=VDD}
N -200 -120 -150 -120 {lab=A}
N -200 -120 -200 -10 {lab=A}
N -200 -10 -150 -10 {lab=A}
N -390 100 -150 100 {lab=B}
N -510 100 -390 100 {lab=B}
N -510 -10 -200 -10 {lab=A}
N -390 -120 -340 -120 {lab=B}
N -390 -120 -390 100 {lab=B}
N -510 -180 -300 -180 {lab=VDD}
N -110 -120 -40 -120 {lab=VDD}
N -300 -120 -230 -120 {lab=VDD}
N -110 100 -50 100 {lab=GND}
N -110 -10 -50 -10 {lab=GND}
N -110 -90 -110 -60 {lab=Y}
N -300 -90 -300 -60 {lab=Y}
N -300 -60 -110 -60 {lab=Y}
N -110 130 -110 180 {lab=#net2}
N -110 210 -70 210 {lab=GND}
N 90 -180 90 -150 {lab=VDD}
N -110 -180 90 -180 {lab=VDD}
N 90 -90 90 -60 {lab=Y}
N -110 -60 90 -60 {lab=Y}
N 90 -120 140 -120 {lab=VDD}
N -510 210 -150 210 {lab=C}
N -200 210 -200 280 {lab=C}
N 50 -120 50 280 {lab=C}
N -200 280 50 280 {lab=C}
N -110 240 -110 310 {lab=#net3}
N -110 370 -110 450 {lab=GND}
N 250 -180 250 -150 {lab=VDD}
N 90 -180 250 -180 {lab=VDD}
N 250 -120 300 -120 {lab=VDD}
N 250 -90 250 -60 {lab=Y}
N 90 -60 250 -60 {lab=Y}
N 250 -60 540 -60 {lab=Y}
N -510 340 -150 340 {lab=D}
N -200 340 -200 400 {lab=D}
N 210 -120 210 400 {lab=D}
N -200 400 210 400 {lab=D}
N -110 340 -80 340 {lab=GND}
C {sky130_fd_pr/nfet_01v8.sym} -130 -10 0 0 {name=M1
W=1.68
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
C {sky130_fd_pr/nfet_01v8.sym} -130 100 0 0 {name=M2
W=1.68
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
C {sky130_fd_pr/pfet_01v8.sym} -130 -120 0 0 {name=M3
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
C {sky130_fd_pr/pfet_01v8.sym} -320 -120 0 0 {name=M4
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
C {ipin.sym} -510 100 0 0 {name=B lab=B}
C {ipin.sym} -510 -10 0 0 {name=A lab=A}
C {lab_pin.sym} -230 -120 0 0 {name=l3 lab=VDD}
C {lab_pin.sym} -40 -120 0 0 {name=l4 lab=VDD}
C {lab_pin.sym} -50 -10 0 0 {name=l5 lab=GND}
C {lab_pin.sym} -50 100 0 0 {name=l6 lab=GND}
C {opin.sym} 540 -60 0 0 {name=Z lab=Y}
C {sky130_fd_pr/nfet_01v8.sym} -130 210 0 0 {name=M5
W=1.68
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
C {lab_pin.sym} -70 210 0 0 {name=l1 lab=GND}
C {ipin.sym} -510 210 0 0 {name=C lab=C}
C {sky130_fd_pr/pfet_01v8.sym} 70 -120 0 0 {name=M6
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
C {lab_pin.sym} 140 -120 0 0 {name=l2 lab=VDD}
C {iopin.sym} -510 -180 0 1 {name=p1 lab=VDD}
C {iopin.sym} -110 450 0 1 {name=p3 lab=GND}
C {sky130_fd_pr/nfet_01v8.sym} -130 340 0 0 {name=M7
W=1.68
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
C {sky130_fd_pr/pfet_01v8.sym} 230 -120 0 0 {name=M8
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
C {lab_pin.sym} 300 -120 0 0 {name=l7 lab=VDD}
C {ipin.sym} -510 340 0 0 {name=D lab=D}
C {lab_pin.sym} -80 340 0 0 {name=l8 lab=GND}
