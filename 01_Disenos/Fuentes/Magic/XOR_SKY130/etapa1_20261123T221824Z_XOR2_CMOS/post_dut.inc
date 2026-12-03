* NGSPICE file created from XOR2_CMOS.ext - technology: sky130A

.subckt XOR2_CMOS A VDD GND B Y
X0 a_6660_0# A VDD VDD sky130_fd_pr__pfet_01v8 ad=4 pd=10 as=4 ps=10 w=4 l=0.3
X1 a_12800_0# B GND GND sky130_fd_pr__nfet_01v8 ad=2 pd=6 as=2 ps=6 w=2 l=0.3
X2 a_260_0# A VDD VDD sky130_fd_pr__pfet_01v8 ad=2 pd=6 as=2 ps=6 w=2 l=0.3
X3 Y A a_12800_0# GND sky130_fd_pr__nfet_01v8 ad=2 pd=6 as=2 ps=6 w=2 l=0.3
X4 Y a_3460_0# a_6660_0# VDD sky130_fd_pr__pfet_01v8 ad=4 pd=10 as=4 ps=10 w=4 l=0.3
X5 a_3460_0# B GND GND sky130_fd_pr__nfet_01v8 ad=1 pd=4 as=1 ps=4 w=1 l=0.3
X6 a_3460_0# B VDD VDD sky130_fd_pr__pfet_01v8 ad=2 pd=6 as=2 ps=6 w=2 l=0.3
X7 Y a_260_0# a_6660_0# VDD sky130_fd_pr__pfet_01v8 ad=4 pd=10 as=4 ps=10 w=4 l=0.3
X8 a_16000_0# a_3460_0# GND GND sky130_fd_pr__nfet_01v8 ad=2 pd=6 as=2 ps=6 w=2 l=0.3
X9 a_6660_0# B VDD VDD sky130_fd_pr__pfet_01v8 ad=4 pd=10 as=4 ps=10 w=4 l=0.3
X10 Y a_260_0# a_16000_0# GND sky130_fd_pr__nfet_01v8 ad=2 pd=6 as=2 ps=6 w=2 l=0.3
X11 a_260_0# A GND GND sky130_fd_pr__nfet_01v8 ad=1 pd=4 as=1 ps=4 w=1 l=0.3
C0 a_6660_0# a_3460_0# 1.8097f
C1 a_260_0# a_12800_0# 0.26853f
C2 B a_260_0# 0.44831f
C3 a_16000_0# a_260_0# 0.36017f
C4 Y a_12800_0# 0.89992f
C5 Y B 0.36737f
C6 Y a_16000_0# 0.31996f
C7 VDD a_12800_0# 0.03273f
C8 B VDD 1.08679f
C9 a_260_0# A 0.77227f
C10 a_6660_0# a_12800_0# 0
C11 B a_6660_0# 0.79713f
C12 Y A 0.43729f
C13 a_3460_0# a_12800_0# 0.29647f
C14 B a_3460_0# 3.28741f
C15 a_16000_0# a_3460_0# 0.56852f
C16 Y a_260_0# 0.83953f
C17 VDD A 4.77467f
C18 a_260_0# VDD 3.27396f
C19 a_6660_0# A 0.6953f
C20 a_3460_0# A 0.38017f
C21 Y VDD 0.53838f
C22 a_6660_0# a_260_0# 0.6979f
C23 B a_12800_0# 0.44784f
C24 a_3460_0# a_260_0# 0.3258f
C25 a_16000_0# a_12800_0# 0.01636f
C26 Y a_6660_0# 0.61835f
C27 B a_16000_0# 0
C28 Y a_3460_0# 1.32068f
C29 a_6660_0# VDD 1.06935f
C30 a_3460_0# VDD 0.73444f
C31 a_12800_0# A 0.29746f
C32 B A 0.36136f
C33 Y GND 10.01377f
C34 VDD GND 26.25266f
C35 a_16000_0# GND 2.65287f
C36 a_12800_0# GND 5.27858f
C37 a_6660_0# GND 11.44948f
.ends
