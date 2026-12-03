v {xschem version=3.4.8RC file_version=1.3}
G {}
K {}
V {}
S {}
F {}
E {}
N 90 -310 90 -240 {lab=VDD}
N 90 -180 90 -130 {lab=#net1}
N 180 110 180 130 {lab=Z}
N 90 110 180 110 {lab=Z}
N 90 -70 90 -40 {lab=#net2}
N -10 110 90 110 {lab=Z}
N -10 110 -10 130 {lab=Z}
N 90 -210 190 -210 {lab=VDD}
N 90 -100 190 -100 {lab=VDD}
N 180 160 230 160 {lab=0}
N -10 160 40 160 {lab=0}
N -160 -210 50 -210 {lab=A}
N -160 160 -50 160 {lab=A}
N -240 -110 -160 -110 {lab=A}
N 140 160 140 260 {lab=B}
N -100 260 140 260 {lab=B}
N -100 -100 50 -100 {lab=B}
N -10 190 -10 320 {lab=#net3}
N 180 190 180 290 {lab=#net3}
N -10 290 180 290 {lab=#net3}
N 90 20 90 110 {lab=Z}
N -160 -210 -160 160 {lab=A}
N -100 -100 -100 260 {lab=B}
N 180 110 390 110 {lab=Z}
N 340 110 340 140 {lab=Z}
N -250 40 -190 40 {lab=B}
N -190 40 -190 190 {lab=B}
N -190 190 -100 190 {lab=B}
N -230 -10 -230 240 {lab=C}
N 20 -10 50 -10 {lab=C}
N 20 -10 20 70 {lab=C}
N 300 70 300 170 {lab=C}
N 20 70 300 70 {lab=C}
N -230 -10 20 -10 {lab=C}
N 340 200 340 250 {lab=#net3}
N 180 250 340 250 {lab=#net3}
N 340 170 370 170 {lab=0}
N 90 -10 190 -10 {lab=VDD}
C {sky130_fd_pr/nfet_01v8.sym} -30 160 0 0 {name=M1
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
C {sky130_fd_pr/nfet_01v8.sym} 160 160 0 0 {name=M2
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
C {sky130_fd_pr/pfet_01v8.sym} 70 -100 0 0 {name=M3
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
C {sky130_fd_pr/pfet_01v8.sym} 70 -210 0 0 {name=M4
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
C {ipin.sym} -240 -110 0 0 {name=p2 lab=A}
C {ipin.sym} -250 40 0 0 {name=p3 lab=B
}
C {vdd.sym} 190 -100 1 0 {name=l4 lab=VDD}
C {gnd.sym} 230 160 0 0 {name=l5 lab=0}
C {gnd.sym} 40 160 0 0 {name=l6 lab=0}
C {opin.sym} 390 110 0 0 {name=p4 lab=Z}
C {sky130_fd_pr/pfet_01v8.sym} 70 -10 0 0 {name=M5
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
C {sky130_fd_pr/nfet_01v8.sym} 320 170 0 0 {name=M6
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
C {ipin.sym} -230 240 0 0 {name=p6 lab=C}
C {gnd.sym} 370 170 0 0 {name=l1 lab=0}
C {vdd.sym} 190 -10 1 0 {name=l2 lab=VDD}
C {iopin.sym} 90 -310 0 0 {name=p1 lab=VDD}
C {iopin.sym} -10 320 0 0 {name=p5 lab=GND}
