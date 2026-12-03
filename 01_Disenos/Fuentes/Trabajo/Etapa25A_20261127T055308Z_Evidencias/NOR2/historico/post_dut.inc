* NGSPICE file created from NOR2_COMPACT.ext - technology: sky130A

.subckt NOR2_COMPACT A B Z VDD GND
X0 a_88_188# A VDD VDD sky130_fd_pr__pfet_01v8 ad=0.0693 pd=0.75 as=0.1218 ps=1.42 w=0.42 l=0.15
X1 Z B a_88_188# VDD sky130_fd_pr__pfet_01v8 ad=0.1218 pd=1.42 as=0.0693 ps=0.75 w=0.42 l=0.15
X2 Z A GND GND sky130_fd_pr__nfet_01v8 ad=0.0693 pd=0.75 as=0.1218 ps=1.42 w=0.42 l=0.15
X3 GND B Z GND sky130_fd_pr__nfet_01v8 ad=0.1218 pd=1.42 as=0.0693 ps=0.75 w=0.42 l=0.15
C0 B Z 0.02867f
C1 B A 0.05925f
C2 Z A 0.01101f
C3 B VDD 0.02362f
C4 a_88_188# Z 0.00633f
C5 VDD Z 0.01848f
C6 a_88_188# A 0
C7 VDD A 0.02933f
C8 a_88_188# VDD 0.00288f
C9 Z GND 0.241f
C10 VDD GND 0.36264f
C11 a_88_188# GND 0.18554f
.ends
