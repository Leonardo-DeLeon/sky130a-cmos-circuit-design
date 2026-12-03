* NGSPICE file created from INV.ext - technology: sky130A

.subckt INV input out VDD GND
X0 out input VDD VDD sky130_fd_pr__pfet_01v8 ad=0.1218 pd=1.42 as=0.1218 ps=1.42 w=0.42 l=0.15
X1 out input GND GND sky130_fd_pr__nfet_01v8 ad=0.1218 pd=1.42 as=0.1218 ps=1.42 w=0.42 l=0.15
C0 input VDD 0.03575f
C1 VDD out 0.02072f
C2 input out 0.01428f
C3 out GND 0.22709f
C4 VDD GND 0.39553f
.ends
