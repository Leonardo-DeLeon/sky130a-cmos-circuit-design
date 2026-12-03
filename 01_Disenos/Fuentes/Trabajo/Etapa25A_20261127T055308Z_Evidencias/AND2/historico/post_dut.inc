* NGSPICE file created from AND2_COMPACT.ext - technology: sky130A

.subckt AND2_COMPACT A B Z VDD GND
X0 VDD B a_0_0# VDD sky130_fd_pr__pfet_01v8 ad=0.0882 pd=0.84 as=0.0693 ps=0.75 w=0.42 l=0.15
X1 Z a_0_0# VDD VDD sky130_fd_pr__pfet_01v8 ad=0.1722 pd=1.66 as=0.0882 ps=0.84 w=0.42 l=0.15
X2 a_0_0# A VDD VDD sky130_fd_pr__pfet_01v8 ad=0.0693 pd=0.75 as=0.1218 ps=1.42 w=0.42 l=0.15
X3 Z a_0_0# GND GND sky130_fd_pr__nfet_01v8 ad=0.1722 pd=1.66 as=0.0882 ps=0.84 w=0.42 l=0.15
X4 a_88_0# A a_0_0# GND sky130_fd_pr__nfet_01v8 ad=0.0693 pd=0.75 as=0.1218 ps=1.42 w=0.42 l=0.15
X5 GND B a_88_0# GND sky130_fd_pr__nfet_01v8 ad=0.0882 pd=0.84 as=0.0693 ps=0.75 w=0.42 l=0.15
C0 B VDD 0.02843f
C1 A VDD 0.03335f
C2 VDD Z 0.02203f
C3 B a_88_0# 0
C4 A a_88_0# 0
C5 VDD a_0_0# 0.1632f
C6 Z a_88_0# 0
C7 B A 0.06107f
C8 a_0_0# a_88_0# 0.00542f
C9 B Z 0
C10 A Z 0
C11 B a_0_0# 0.03608f
C12 A a_0_0# 0.02297f
C13 Z a_0_0# 0.03473f
C14 Z GND 0.33061f
C15 VDD GND 0.78285f
C16 a_88_0# GND 0.00684f
.ends
