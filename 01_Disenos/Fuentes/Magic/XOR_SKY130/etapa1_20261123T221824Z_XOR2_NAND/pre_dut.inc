.subckt XOR2_NAND A B VDD GND Y
*.ipin A
*.ipin B
*.iopin VDD
*.iopin GND
*.opin Y
x1 A B VDD GND T1 NAND
x2 A T1 VDD GND T2 NAND
x3 B T1 VDD GND T3 NAND
x4 T2 T3 VDD GND Y NAND
.ends


* expanding   symbol:  NAND.sym # of pins=5
** sym_path: @WINDOWS_HISTORICO@/XOR_SKY130/NAND.sym
** sch_path: @WINDOWS_HISTORICO@/XOR_SKY130/NAND.sch
.subckt NAND A B VDD GND Z
*.ipin B
*.ipin A
*.opin Z
*.ipin VDD
*.ipin GND
XM1 Z A net1 GND sky130_fd_pr__nfet_01v8 L=0.3 W=3 nf=1 ad=0.87 as=0.87 pd=6.58 ps=6.58 nrd=0.0966666666666667
+ nrs=0.0966666666666667 sa=0 sb=0 sd=0 mult=1
XM2 net1 B GND GND sky130_fd_pr__nfet_01v8 L=0.3 W=3 nf=1 ad=0.87 as=0.87 pd=6.58 ps=6.58 nrd=0.0966666666666667
+ nrs=0.0966666666666667 sa=0 sb=0 sd=0 mult=1
XM3 Z A VDD VDD sky130_fd_pr__pfet_01v8 L=0.3 W=2 nf=1 ad=0.58 as=0.58 pd=4.58 ps=4.58 nrd=0.145 nrs=0.145 sa=0 sb=0 sd=0 mult=1
XM4 Z B VDD VDD sky130_fd_pr__pfet_01v8 L=0.3 W=2 nf=1 ad=0.58 as=0.58 pd=4.58 ps=4.58 nrd=0.145 nrs=0.145 sa=0 sb=0 sd=0 mult=1
.ends

.GLOBAL VDD
