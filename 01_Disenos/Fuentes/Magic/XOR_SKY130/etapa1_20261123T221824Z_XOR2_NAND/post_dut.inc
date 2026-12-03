* NGSPICE file created from XOR2_NAND.ext - technology: sky130A

.subckt XOR2_NAND A VDD B GND Y
X0 a_6660_0# A VDD VDD sky130_fd_pr__pfet_01v8 ad=2 pd=6 as=2 ps=6 w=2 l=0.3
X1 a_13060_0# B VDD VDD sky130_fd_pr__pfet_01v8 ad=2 pd=6 as=2 ps=6 w=2 l=0.3
X2 a_22400_0# a_13060_0# GND GND sky130_fd_pr__nfet_01v8 ad=3 pd=8 as=3 ps=8 w=3 l=0.3
X3 a_260_0# A VDD VDD sky130_fd_pr__pfet_01v8 ad=2 pd=6 as=2 ps=6 w=2 l=0.3
X4 Y a_6660_0# VDD VDD sky130_fd_pr__pfet_01v8 ad=2 pd=6 as=2 ps=6 w=2 l=0.3
X5 Y a_13060_0# VDD VDD sky130_fd_pr__pfet_01v8 ad=2 pd=6 as=2 ps=6 w=2 l=0.3
X6 Y a_6660_0# a_22400_0# GND sky130_fd_pr__nfet_01v8 ad=3 pd=8 as=3 ps=8 w=3 l=0.3
X7 a_3200_0# B GND GND sky130_fd_pr__nfet_01v8 ad=3 pd=8 as=3 ps=8 w=3 l=0.3
X8 a_9600_0# a_260_0# GND GND sky130_fd_pr__nfet_01v8 ad=3 pd=8 as=3 ps=8 w=3 l=0.3
X9 a_260_0# A a_3200_0# GND sky130_fd_pr__nfet_01v8 ad=3 pd=8 as=3 ps=8 w=3 l=0.3
X10 a_260_0# B VDD VDD sky130_fd_pr__pfet_01v8 ad=2 pd=6 as=2 ps=6 w=2 l=0.3
X11 a_16000_0# a_260_0# GND GND sky130_fd_pr__nfet_01v8 ad=3 pd=8 as=3 ps=8 w=3 l=0.3
X12 a_6660_0# a_260_0# VDD VDD sky130_fd_pr__pfet_01v8 ad=2 pd=6 as=2 ps=6 w=2 l=0.3
X13 a_6660_0# A a_9600_0# GND sky130_fd_pr__nfet_01v8 ad=3 pd=8 as=3 ps=8 w=3 l=0.3
X14 a_13060_0# B a_16000_0# GND sky130_fd_pr__nfet_01v8 ad=3 pd=8 as=3 ps=8 w=3 l=0.3
X15 a_13060_0# a_260_0# VDD VDD sky130_fd_pr__pfet_01v8 ad=2 pd=6 as=2 ps=6 w=2 l=0.3
C0 VDD a_3200_0# 0.26516f
C1 a_9600_0# a_6660_0# 0.84937f
C2 a_13060_0# a_6660_0# 1.36383f
C3 B a_3200_0# 0.94249f
C4 a_260_0# A 0.82206f
C5 a_6660_0# VDD 1.34019f
C6 a_9600_0# A 0.28622f
C7 a_6660_0# B 0.42279f
C8 a_16000_0# a_6660_0# 0.28582f
C9 a_260_0# a_9600_0# 0.45957f
C10 VDD A 3.94111f
C11 a_22400_0# a_6660_0# 0.50862f
C12 a_260_0# a_13060_0# 0.58091f
C13 Y a_13060_0# 1.22134f
C14 A B 0.24684f
C15 a_260_0# VDD 5.77987f
C16 Y VDD 0.71956f
C17 a_9600_0# a_13060_0# 0.00523f
C18 a_260_0# B 3.73185f
C19 a_9600_0# VDD 0.28861f
C20 a_260_0# a_16000_0# 0.35919f
C21 Y a_16000_0# 0.0078f
C22 a_13060_0# VDD 1.3447f
C23 a_9600_0# B 0.27215f
C24 Y a_22400_0# 0.38455f
C25 a_6660_0# a_3200_0# 0
C26 a_13060_0# B 0.82027f
C27 a_16000_0# a_13060_0# 0.87318f
C28 VDD B 1.23356f
C29 a_16000_0# VDD 0.31833f
C30 a_13060_0# a_22400_0# 0.70646f
C31 A a_3200_0# 0.41973f
C32 a_22400_0# VDD 0.03273f
C33 a_16000_0# B 0.39208f
C34 a_260_0# a_3200_0# 0.31521f
C35 a_6660_0# A 0.57967f
C36 a_260_0# a_6660_0# 0.59658f
C37 Y a_6660_0# 1.03643f
C38 Y GND 8.59166f
C39 VDD GND 37.7971f
C40 a_22400_0# GND 7.16229f
C41 a_16000_0# GND 2.43651f
C42 a_9600_0# GND 4.85702f
C43 a_3200_0# GND 1.83098f
.ends
