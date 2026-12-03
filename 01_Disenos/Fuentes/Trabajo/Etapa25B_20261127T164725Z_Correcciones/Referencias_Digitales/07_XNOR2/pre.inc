** sch_path: @MAGIC_HISTORICO@/etapa4B_XNOR2_20261124T015229Z/XNOR2.sch
.subckt XNOR2 A B VDD GND Y
*.ipin A
*.ipin B
*.iopin VDD
*.iopin GND
*.opin Y
x1 A B VDD GND n1 NAND
x2 A n1 VDD GND n2 NAND
x3 B n1 VDD GND n3 NAND
x4 n2 n3 VDD GND xor_ab NAND
x5 xor_ab VDD GND Y inver
.ends

* expanding   symbol:  NAND.sym # of pins=5
** sym_path: @MAGIC_HISTORICO@/etapa4B_XNOR2_20261124T015229Z/NAND.sym
** sch_path: @MAGIC_HISTORICO@/etapa4B_XNOR2_20261124T015229Z/NAND.sch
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


* expanding   symbol:  inver.sym # of pins=4
** sym_path: @MAGIC_HISTORICO@/etapa4B_XNOR2_20261124T015229Z/inver.sym
** sch_path: @MAGIC_HISTORICO@/etapa4B_XNOR2_20261124T015229Z/inver.sch
.subckt inver input VDD GND out
*.ipin input
*.opin out
*.iopin VDD
*.iopin GND
XM1 out input GND GND sky130_fd_pr__nfet_01v8 L=0.15 W=0.42 nf=1 ad=0.1218 as=0.1218 pd=1.42 ps=1.42 nrd=0.69047619047619
+ nrs=0.69047619047619 sa=0 sb=0 sd=0 mult=1
XM2 out input VDD VDD sky130_fd_pr__pfet_01v8 L=0.15 W=0.42 nf=1 ad=0.1218 as=0.1218 pd=1.42 ps=1.42 nrd=0.69047619047619
+ nrs=0.69047619047619 sa=0 sb=0 sd=0 mult=1
.ends

.GLOBAL VDD
