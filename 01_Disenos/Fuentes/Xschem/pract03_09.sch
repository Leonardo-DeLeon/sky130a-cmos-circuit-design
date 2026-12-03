v {xschem version=3.4.8RC file_version=1.3}
G {}
K {}
V {}
S {}
F {}
E {}
N -110 -60 -110 -40 {lab=Z}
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
N -110 130 -110 240 {lab=0}
N -510 -180 -300 -180 {lab=VDD}
N -110 -120 -40 -120 {lab=VDD}
N -300 -120 -230 -120 {lab=VDD}
N -110 100 -50 100 {lab=0}
N -110 -10 -50 -10 {lab=0}
N -110 -60 0 -60 {lab=Z}
N -110 -90 -110 -60 {lab=Z}
N -300 -90 -300 -60 {lab=Z}
N -300 -60 -110 -60 {lab=Z}
C {sky130_fd_pr/nfet_01v8.sym} -130 -10 0 0 {name=M1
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
C {sky130_fd_pr/nfet_01v8.sym} -130 100 0 0 {name=M2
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
C {sky130_fd_pr/pfet_01v8.sym} -130 -120 0 0 {name=M3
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
C {sky130_fd_pr/pfet_01v8.sym} -320 -120 0 0 {name=M4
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
C {ipin.sym} -510 100 0 0 {name=B lab=B}
C {ipin.sym} -510 -10 0 0 {name=A lab=A}
C {vdd.sym} -510 -180 0 0 {name=l1 lab=VDD}
C {gnd.sym} -110 240 0 0 {name=l2 lab=0}
C {vdd.sym} -230 -120 0 0 {name=l3 lab=VDD}
C {vdd.sym} -40 -120 0 0 {name=l4 lab=VDD}
C {gnd.sym} -50 -10 0 0 {name=l5 lab=0}
C {gnd.sym} -50 100 0 0 {name=l6 lab=0}
C {opin.sym} 0 -60 0 0 {name=Z lab=Z}
