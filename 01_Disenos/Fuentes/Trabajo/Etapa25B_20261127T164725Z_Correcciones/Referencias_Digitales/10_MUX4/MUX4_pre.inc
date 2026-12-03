** sch_path: @MAGIC_HISTORICO@/etapa7_20261124T032409Z_MUX/diseno/MUX4.sch
.subckt MUX4 D0 D1 D2 D3 S0 S1 Y VDD GND
*.PININFO D0:I D1:I D2:I D3:I S0:I S1:I Y:O VDD:B GND:B
x_01 D0 D1 S0 Y01 VDD GND MUX2
x_23 D2 D3 S0 Y23 VDD GND MUX2
x_y Y01 Y23 S1 Y VDD GND MUX2
.ends

* expanding   symbol:  MUX2.sym # of pins=6
** sym_path: @MAGIC_HISTORICO@/etapa7_20261124T032409Z_MUX/diseno/MUX2.sym
** sch_path: @MAGIC_HISTORICO@/etapa7_20261124T032409Z_MUX/diseno/MUX2.sch
.subckt MUX2 D0 D1 S Y VDD GND
*.PININFO D0:I D1:I S:I Y:O VDD:B GND:B
x_inv S VDD GND SN inver
x_lo D0 SN VDD GND N0 NAND
x_hi D1 S VDD GND N1 NAND
x_y N0 N1 VDD GND Y NAND
.ends


* expanding   symbol:  inver.sym # of pins=4
** sym_path: @MAGIC_HISTORICO@/etapa7_20261124T032409Z_MUX/diseno/inver.sym
** sch_path: @MAGIC_HISTORICO@/etapa7_20261124T032409Z_MUX/diseno/inver.sch
.subckt inver input VDD GND out
*.PININFO input:I out:O VDD:B GND:B
XM1 out input GND GND sky130_fd_pr__nfet_01v8 L=0.15 W=0.42 nf=1 ad=0.1218 as=0.1218 pd=1.42 ps=1.42 nrd=0.69047619047619
+ nrs=0.69047619047619 sa=0 sb=0 sd=0 mult=1
XM2 out input VDD VDD sky130_fd_pr__pfet_01v8 L=0.15 W=0.42 nf=1 ad=0.1218 as=0.1218 pd=1.42 ps=1.42 nrd=0.69047619047619
+ nrs=0.69047619047619 sa=0 sb=0 sd=0 mult=1
.ends


* expanding   symbol:  NAND.sym # of pins=5
** sym_path: @MAGIC_HISTORICO@/etapa7_20261124T032409Z_MUX/diseno/NAND.sym
** sch_path: @MAGIC_HISTORICO@/etapa7_20261124T032409Z_MUX/diseno/NAND.sch
.subckt NAND A B VDD GND Z
*.PININFO B:I A:I Z:O VDD:I GND:I
XM1 Z A net1 GND sky130_fd_pr__nfet_01v8 L=0.3 W=3 nf=1 ad=0.87 as=0.87 pd=6.58 ps=6.58 nrd=0.0966666666666667
+ nrs=0.0966666666666667 sa=0 sb=0 sd=0 mult=1
XM2 net1 B GND GND sky130_fd_pr__nfet_01v8 L=0.3 W=3 nf=1 ad=0.87 as=0.87 pd=6.58 ps=6.58 nrd=0.0966666666666667
+ nrs=0.0966666666666667 sa=0 sb=0 sd=0 mult=1
XM3 Z A VDD VDD sky130_fd_pr__pfet_01v8 L=0.3 W=2 nf=1 ad=0.58 as=0.58 pd=4.58 ps=4.58 nrd=0.145 nrs=0.145 sa=0 sb=0 sd=0 mult=1
XM4 Z B VDD VDD sky130_fd_pr__pfet_01v8 L=0.3 W=2 nf=1 ad=0.58 as=0.58 pd=4.58 ps=4.58 nrd=0.145 nrs=0.145 sa=0 sb=0 sd=0 mult=1
.ends

.GLOBAL VDD
