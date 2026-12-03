* NGSPICE file created from XNOR2.ext - technology: sky130A

.subckt XNOR2 A B VDD GND Y
X0 a_6660_0# A VDD VDD sky130_fd_pr__pfet_01v8 ad=2 pd=6 as=2 ps=6 w=2 l=0.3
X1 a_13060_0# B VDD VDD sky130_fd_pr__pfet_01v8 ad=2 pd=6 as=2 ps=6 w=2 l=0.3
X2 a_22400_0# a_13060_0# GND GND sky130_fd_pr__nfet_01v8 ad=3 pd=8 as=3 ps=8 w=3 l=0.3
X3 Y xor_ab GND GND sky130_fd_pr__nfet_01v8 ad=0.1218 pd=1.42 as=0.1218 ps=1.42 w=0.42 l=0.15
X4 a_260_0# A VDD VDD sky130_fd_pr__pfet_01v8 ad=2 pd=6 as=2 ps=6 w=2 l=0.3
X5 xor_ab a_6660_0# VDD VDD sky130_fd_pr__pfet_01v8 ad=2 pd=6 as=2 ps=6 w=2 l=0.3
X6 xor_ab a_13060_0# VDD VDD sky130_fd_pr__pfet_01v8 ad=2 pd=6 as=2 ps=6 w=2 l=0.3
X7 xor_ab a_6660_0# a_22400_0# GND sky130_fd_pr__nfet_01v8 ad=3 pd=8 as=3 ps=8 w=3 l=0.3
X8 a_3200_0# B GND GND sky130_fd_pr__nfet_01v8 ad=3 pd=8 as=3 ps=8 w=3 l=0.3
X9 a_9600_0# a_260_0# GND GND sky130_fd_pr__nfet_01v8 ad=3 pd=8 as=3 ps=8 w=3 l=0.3
X10 a_260_0# A a_3200_0# GND sky130_fd_pr__nfet_01v8 ad=3 pd=8 as=3 ps=8 w=3 l=0.3
X11 a_260_0# B VDD VDD sky130_fd_pr__pfet_01v8 ad=2 pd=6 as=2 ps=6 w=2 l=0.3
X12 a_16000_0# a_260_0# GND GND sky130_fd_pr__nfet_01v8 ad=3 pd=8 as=3 ps=8 w=3 l=0.3
X13 a_6660_0# a_260_0# VDD VDD sky130_fd_pr__pfet_01v8 ad=2 pd=6 as=2 ps=6 w=2 l=0.3
X14 a_6660_0# A a_9600_0# GND sky130_fd_pr__nfet_01v8 ad=3 pd=8 as=3 ps=8 w=3 l=0.3
X15 a_13060_0# B a_16000_0# GND sky130_fd_pr__nfet_01v8 ad=3 pd=8 as=3 ps=8 w=3 l=0.3
X16 a_13060_0# a_260_0# VDD VDD sky130_fd_pr__pfet_01v8 ad=2 pd=6 as=2 ps=6 w=2 l=0.3
X17 Y xor_ab VDD VDD sky130_fd_pr__pfet_01v8 ad=0.1218 pd=1.42 as=0.1218 ps=1.42 w=0.42 l=0.15
C0 B a_9600_0# 0.27215f
C1 a_260_0# a_9600_0# 0.45957f
C2 a_260_0# B 3.73185f
C3 a_13060_0# a_16000_0# 0.87318f
C4 a_9600_0# VDD 0.35965f
C5 a_13060_0# a_6660_0# 1.36383f
C6 a_3200_0# a_6660_0# 0
C7 B VDD 1.7446f
C8 a_6660_0# a_22400_0# 0.50862f
C9 A a_3200_0# 0.41973f
C10 xor_ab VDD 0.94453f
C11 a_260_0# VDD 7.68834f
C12 a_13060_0# a_9600_0# 0.00523f
C13 Y xor_ab 0.02037f
C14 a_13060_0# B 0.82027f
C15 a_3200_0# B 0.94249f
C16 a_6660_0# a_16000_0# 0.28582f
C17 a_13060_0# xor_ab 1.38204f
C18 Y VDD 0.0243f
C19 a_13060_0# a_260_0# 0.58091f
C20 a_3200_0# a_260_0# 0.31521f
C21 xor_ab a_22400_0# 0.74022f
C22 A a_6660_0# 0.57967f
C23 a_13060_0# VDD 1.56433f
C24 a_3200_0# VDD 0.34893f
C25 a_22400_0# VDD 0.16734f
C26 a_6660_0# a_9600_0# 0.84937f
C27 B a_16000_0# 0.39208f
C28 a_6660_0# B 0.42279f
C29 a_13060_0# Y 0
C30 A a_9600_0# 0.28622f
C31 a_16000_0# xor_ab 0.0078f
C32 Y a_22400_0# 0
C33 a_260_0# a_16000_0# 0.35919f
C34 a_6660_0# xor_ab 1.05762f
C35 A B 0.24684f
C36 a_260_0# a_6660_0# 0.59658f
C37 a_13060_0# a_22400_0# 0.70646f
C38 a_16000_0# VDD 0.40553f
C39 a_6660_0# VDD 1.5425f
C40 A a_260_0# 0.82206f
C41 A VDD 4.95683f
C42 Y GND 6.0835f
C43 VDD GND 50.26774f
C44 a_22400_0# GND 7.45771f
C45 a_16000_0# GND 2.50819f
C46 a_9600_0# GND 5.04011f
C47 a_3200_0# GND 1.97428f
.ends
