* NGSPICE file created from NAND2.ext - technology: sky130A

.subckt NAND2 A B Z VDD GND
X0 Z B VDD VDD sky130_fd_pr__pfet_01v8 ad=1.7 pd=5.7 as=1.7 ps=5.7 w=2 l=0.3
X1 GND B a_680_n800# GND sky130_fd_pr__nfet_01v8 ad=1.8 pd=7.2 as=1.8 ps=4.2 w=3 l=0.3
X2 Z A VDD VDD sky130_fd_pr__pfet_01v8 ad=1.7 pd=5.7 as=1.7 ps=5.7 w=2 l=0.3
X3 a_680_n800# A Z GND sky130_fd_pr__nfet_01v8 ad=1.8 pd=4.2 as=1.8 ps=7.2 w=3 l=0.3
C0 a_680_n800# Z 0.04523f
C1 a_680_n800# B 0.01372f
C2 B Z 0.1901f
C3 A a_680_n800# 0.01295f
C4 VDD Z 0.44333f
C5 VDD B 0.48616f
C6 A Z 0.11876f
C7 A B 0.04386f
C8 A VDD 0.6892f
C9 Z GND 1.56818f
C10 VDD GND 5.13866f
C11 a_680_n800# GND 0.04436f
.ends
