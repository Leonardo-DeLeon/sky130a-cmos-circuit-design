* NGSPICE file created from NAND4.ext - technology: sky130A

.subckt NAND4_EXTRACTED A B C D Y VDD GND
X0 a_15_0# A Y GND sky130_fd_pr__nfet_01v8 ad=0.375 pd=1.75 as=0.475 ps=2.95 w=1 l=0.15
X1 GND D a_375_0# GND sky130_fd_pr__nfet_01v8 ad=0.475 pd=2.95 as=0.375 ps=1.75 w=1 l=0.15
X2 VDD D Y VDD sky130_fd_pr__pfet_01v8 ad=0.475 pd=2.95 as=0.375 ps=1.75 w=1 l=0.15
X3 a_195_0# B a_15_0# GND sky130_fd_pr__nfet_01v8 ad=0.375 pd=1.75 as=0.375 ps=1.75 w=1 l=0.15
X4 Y C VDD VDD sky130_fd_pr__pfet_01v8 ad=0.375 pd=1.75 as=0.375 ps=1.75 w=1 l=0.15
X5 VDD B Y VDD sky130_fd_pr__pfet_01v8 ad=0.375 pd=1.75 as=0.375 ps=1.75 w=1 l=0.15
X6 a_375_0# C a_195_0# GND sky130_fd_pr__nfet_01v8 ad=0.375 pd=1.75 as=0.375 ps=1.75 w=1 l=0.15
X7 Y A VDD VDD sky130_fd_pr__pfet_01v8 ad=0.375 pd=1.75 as=0.475 ps=2.95 w=1 l=0.15
C0 a_195_0# C 0.00135f
C1 Y B 0.02802f
C2 VDD B 0.05259f
C3 A Y 0.03184f
C4 A VDD 0.05785f
C5 Y a_15_0# 0.0259f
C6 Y C 0.02613f
C7 VDD C 0.05259f
C8 A B 0.0342f
C9 a_15_0# B 0.00135f
C10 C D 0.0342f
C11 Y a_375_0# 0.01316f
C12 A a_15_0# 0.00135f
C13 a_375_0# VDD 0
C14 Y a_195_0# 0.01806f
C15 a_375_0# D 0.00135f
C16 VDD a_195_0# 0.00144f
C17 C B 0.0342f
C18 a_195_0# B 0.00135f
C19 Y VDD 0.24698f
C20 Y D 0.00946f
C21 VDD D 0.05694f
C22 a_375_0# C 0.00135f
C23 Y GND 0.39763f
C24 VDD GND 1.44621f
C25 a_375_0# GND 0.12495f
C26 a_195_0# GND 0.08804f
C27 a_15_0# GND 0.19271f
.ends

