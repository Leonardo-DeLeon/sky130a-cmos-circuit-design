** sch_path: @MAGIC_HISTORICO@/etapa3_OR2_20261123T223246Z/OR2.sch
.subckt OR2 A B Y VDD GND
*.ipin A
*.ipin B
*.opin Y
*.iopin VDD
*.iopin GND
xNOR A B NOR_OUT VDD GND NOR2_COMPACT
xINV NOR_OUT VDD GND Y inver
.ends

* expanding   symbol:  NOR2_COMPACT.sym # of pins=5
** sym_path: @MAGIC_HISTORICO@/etapa3_OR2_20261123T223246Z/NOR2_COMPACT.sym
** sch_path: @MAGIC_HISTORICO@/etapa3_OR2_20261123T223246Z/NOR2_COMPACT.sch
.subckt NOR2_COMPACT A B Z VDD GND
*.ipin A
*.ipin B
*.opin Z
*.ipin VDD
*.ipin GND
XM1 Z A GND GND sky130_fd_pr__nfet_01v8 L=0.15 W=0.42 nf=1 ad=0.1218 as=0.1218 pd=1.42 ps=1.42 nrd=0.69047619047619
+ nrs=0.69047619047619 sa=0 sb=0 sd=0 mult=1
XM2 Z B GND GND sky130_fd_pr__nfet_01v8 L=0.15 W=0.42 nf=1 ad=0.1218 as=0.1218 pd=1.42 ps=1.42 nrd=0.69047619047619
+ nrs=0.69047619047619 sa=0 sb=0 sd=0 mult=1
XM3 Z B net1 VDD sky130_fd_pr__pfet_01v8 L=0.15 W=0.42 nf=1 ad=0.1218 as=0.1218 pd=1.42 ps=1.42 nrd=0.69047619047619
+ nrs=0.69047619047619 sa=0 sb=0 sd=0 mult=1
XM4 net1 A VDD VDD sky130_fd_pr__pfet_01v8 L=0.15 W=0.42 nf=1 ad=0.1218 as=0.1218 pd=1.42 ps=1.42 nrd=0.69047619047619
+ nrs=0.69047619047619 sa=0 sb=0 sd=0 mult=1
.ends


* expanding   symbol:  inver.sym # of pins=4
** sym_path: @MAGIC_HISTORICO@/etapa3_OR2_20261123T223246Z/inver.sym
** sch_path: @MAGIC_HISTORICO@/etapa3_OR2_20261123T223246Z/inver.sch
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
