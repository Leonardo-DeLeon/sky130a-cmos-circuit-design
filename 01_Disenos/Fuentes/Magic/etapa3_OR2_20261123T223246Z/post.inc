* NGSPICE file created from OR2.ext - technology: sky130A

.subckt OR2 A B Y VDD GND
X0 Y a_88_0# VDD VDD sky130_fd_pr__pfet_01v8 ad=0.1218 pd=1.42 as=0.1218 ps=1.42 w=0.42 l=0.15
X1 a_88_188# A VDD VDD sky130_fd_pr__pfet_01v8 ad=0.0693 pd=0.75 as=0.1218 ps=1.42 w=0.42 l=0.15
X2 Y a_88_0# GND GND sky130_fd_pr__nfet_01v8 ad=0.1218 pd=1.42 as=0.1218 ps=1.42 w=0.42 l=0.15
X3 a_88_0# B a_88_188# VDD sky130_fd_pr__pfet_01v8 ad=0.1218 pd=1.42 as=0.0693 ps=0.75 w=0.42 l=0.15
X4 a_88_0# A GND GND sky130_fd_pr__nfet_01v8 ad=0.0693 pd=0.75 as=0.1218 ps=1.42 w=0.42 l=0.15
X5 GND B a_88_0# GND sky130_fd_pr__nfet_01v8 ad=0.1218 pd=1.42 as=0.0693 ps=0.75 w=0.42 l=0.15
C0 a_88_188# A 0
C1 B A 0.05925f
C2 VDD Y 0.02122f
C3 a_88_188# VDD 0.00743f
C4 B VDD 0.02891f
C5 a_88_0# Y 0.02946f
C6 a_88_188# a_88_0# 0.00633f
C7 B a_88_0# 0.03944f
C8 VDD A 0.03575f
C9 a_88_0# A 0.01323f
C10 VDD a_88_0# 0.11665f
C11 B Y 0
C12 Y GND 0.52065f
C13 VDD GND 1.33998f
C14 a_88_188# GND 0.17979f
C15 a_88_0# GND 0.08601f
.ends
