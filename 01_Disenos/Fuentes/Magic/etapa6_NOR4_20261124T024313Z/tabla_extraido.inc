* NGSPICE file created from NOR4.ext - technology: sky130A

.subckt NOR4_EXTRACTED A B C D Y VDD GND
X0 GND A Y GND sky130_fd_pr__nfet_01v8 ad=0.375 pd=1.75 as=0.475 ps=2.95 w=1 l=0.15
X1 Y D GND GND sky130_fd_pr__nfet_01v8 ad=0.475 pd=2.95 as=0.375 ps=1.75 w=1 l=0.15
X2 Y D a_375_340# VDD sky130_fd_pr__pfet_01v8 ad=0.475 pd=2.95 as=0.375 ps=1.75 w=1 l=0.15
X3 Y B GND GND sky130_fd_pr__nfet_01v8 ad=0.375 pd=1.75 as=0.375 ps=1.75 w=1 l=0.15
X4 a_375_340# C a_195_340# VDD sky130_fd_pr__pfet_01v8 ad=0.375 pd=1.75 as=0.375 ps=1.75 w=1 l=0.15
X5 a_195_340# B a_15_340# VDD sky130_fd_pr__pfet_01v8 ad=0.375 pd=1.75 as=0.375 ps=1.75 w=1 l=0.15
X6 GND C Y GND sky130_fd_pr__nfet_01v8 ad=0.375 pd=1.75 as=0.375 ps=1.75 w=1 l=0.15
X7 a_15_340# A VDD VDD sky130_fd_pr__pfet_01v8 ad=0.375 pd=1.75 as=0.475 ps=2.95 w=1 l=0.15
C0 VDD D 0.04284f
C1 a_375_340# C 0
C2 a_195_340# C 0
C3 Y B 0.0281f
C4 VDD B 0.04454f
C5 A Y 0.02755f
C6 A VDD 0.05689f
C7 Y a_15_340# 0.01489f
C8 VDD a_15_340# 0.02264f
C9 Y C 0.02949f
C10 VDD C 0.04315f
C11 A B 0.02413f
C12 a_15_340# B 0
C13 C D 0.02413f
C14 Y a_375_340# 0.02446f
C15 A a_15_340# 0
C16 a_375_340# VDD 0.00359f
C17 Y a_195_340# 0.0195f
C18 a_375_340# D 0
C19 VDD a_195_340# 0.00677f
C20 C B 0.0342f
C21 a_195_340# B 0
C22 Y VDD 0.07951f
C23 Y D 0.0337f
C24 Y GND 0.83028f
C25 VDD GND 1.20949f
C26 a_375_340# GND 0.10055f
C27 a_195_340# GND 0.09912f
C28 a_15_340# GND 0.00144f
.ends

