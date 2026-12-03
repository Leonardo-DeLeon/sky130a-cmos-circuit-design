** sch_path: @MAGIC_HISTORICO@/etapa13_20261124T062204Z_CMP4/diseno/CMP4.sch
.subckt CMP4 A3 A2 A1 A0 B3 B2 B1 B0 GT EQ LT VDD GND
*.PININFO A3:I A2:I A1:I A0:I B3:I B2:I B1:I B0:I GT:O EQ:O LT:O VDD:B GND:B
xCMP2_H A3 A2 B3 B2 GT_H EQ_H LT_H VDD GND CMP2
xCMP2_L A1 A0 B1 B0 GT_L EQ_L LT_L VDD GND CMP2
xPG EQ_H GT_L PG VDD GND AND2_COMPACT
xEQ EQ_H EQ_L EQ VDD GND AND2_COMPACT
xPL EQ_H LT_L PL VDD GND AND2_COMPACT
xGT GT_H PG GT VDD GND OR2
xLT LT_H PL LT VDD GND OR2
.ends

* expanding   symbol:  CMP2.sym # of pins=9
** sym_path: @MAGIC_HISTORICO@/etapa13_20261124T062204Z_CMP4/diseno/CMP2.sym
** sch_path: @MAGIC_HISTORICO@/etapa13_20261124T062204Z_CMP4/diseno/CMP2.sch
.subckt CMP2 A1 A0 B1 B0 GT EQ LT VDD GND
*.PININFO A1:I A0:I B1:I B0:I GT:O EQ:O LT:O VDD:B GND:B
xMSB A1 B1 G1 E1 L1 VDD GND CMP1
xLSB A0 B0 G0 E0 L0 VDD GND CMP1
xPG E1 G0 PG VDD GND AND2_COMPACT
xEQ E1 E0 EQ VDD GND AND2_COMPACT
xPL E1 L0 PL VDD GND AND2_COMPACT
xGT G1 PG GT VDD GND OR2
xLT L1 PL LT VDD GND OR2
.ends


* expanding   symbol:  AND2_COMPACT.sym # of pins=5
** sym_path: @MAGIC_HISTORICO@/etapa13_20261124T062204Z_CMP4/diseno/AND2_COMPACT.sym
** sch_path: @MAGIC_HISTORICO@/etapa13_20261124T062204Z_CMP4/diseno/AND2_COMPACT.sch
.subckt AND2_COMPACT A B Z VDD GND
*.PININFO A:I B:I Z:O VDD:I GND:I
XM1 X A VDD VDD sky130_fd_pr__pfet_01v8 L=0.15 W=0.42 nf=1 ad=0.1218 as=0.1218 pd=1.42 ps=1.42 nrd=0.69047619047619
+ nrs=0.69047619047619 sa=0 sb=0 sd=0 mult=1
XM2 X B VDD VDD sky130_fd_pr__pfet_01v8 L=0.15 W=0.42 nf=1 ad=0.1218 as=0.1218 pd=1.42 ps=1.42 nrd=0.69047619047619
+ nrs=0.69047619047619 sa=0 sb=0 sd=0 mult=1
XM3 Z X VDD VDD sky130_fd_pr__pfet_01v8 L=0.15 W=0.42 nf=1 ad=0.1218 as=0.1218 pd=1.42 ps=1.42 nrd=0.69047619047619
+ nrs=0.69047619047619 sa=0 sb=0 sd=0 mult=1
XM4 X A N GND sky130_fd_pr__nfet_01v8 L=0.15 W=0.42 nf=1 ad=0.1218 as=0.1218 pd=1.42 ps=1.42 nrd=0.69047619047619
+ nrs=0.69047619047619 sa=0 sb=0 sd=0 mult=1
XM5 N B GND GND sky130_fd_pr__nfet_01v8 L=0.15 W=0.42 nf=1 ad=0.1218 as=0.1218 pd=1.42 ps=1.42 nrd=0.69047619047619
+ nrs=0.69047619047619 sa=0 sb=0 sd=0 mult=1
XM6 Z X GND GND sky130_fd_pr__nfet_01v8 L=0.15 W=0.42 nf=1 ad=0.1218 as=0.1218 pd=1.42 ps=1.42 nrd=0.69047619047619
+ nrs=0.69047619047619 sa=0 sb=0 sd=0 mult=1
.ends


* expanding   symbol:  OR2.sym # of pins=5
** sym_path: @MAGIC_HISTORICO@/etapa13_20261124T062204Z_CMP4/diseno/OR2.sym
** sch_path: @MAGIC_HISTORICO@/etapa13_20261124T062204Z_CMP4/diseno/OR2.sch
.subckt OR2 A B Y VDD GND
*.PININFO A:I B:I Y:O VDD:B GND:B
xNOR A B NOR_OUT VDD GND NOR2_COMPACT
xINV NOR_OUT VDD GND Y inver
.ends


* expanding   symbol:  CMP1.sym # of pins=7
** sym_path: @MAGIC_HISTORICO@/etapa13_20261124T062204Z_CMP4/diseno/CMP1.sym
** sch_path: @MAGIC_HISTORICO@/etapa13_20261124T062204Z_CMP4/diseno/CMP1.sch
.subckt CMP1 A B GT EQ LT VDD GND
*.PININFO A:I B:I GT:O EQ:O LT:O VDD:B GND:B
xIA A VDD GND nA inver
xIB B VDD GND nB inver
xEQ A B VDD GND EQ XNOR2
xGT A nB GT VDD GND AND2_COMPACT
xLT nA B LT VDD GND AND2_COMPACT
.ends


* expanding   symbol:  NOR2_COMPACT.sym # of pins=5
** sym_path: @MAGIC_HISTORICO@/etapa13_20261124T062204Z_CMP4/diseno/NOR2_COMPACT.sym
** sch_path: @MAGIC_HISTORICO@/etapa13_20261124T062204Z_CMP4/diseno/NOR2_COMPACT.sch
.subckt NOR2_COMPACT A B Z VDD GND
*.PININFO A:I B:I Z:O VDD:I GND:I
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
** sym_path: @MAGIC_HISTORICO@/etapa13_20261124T062204Z_CMP4/diseno/inver.sym
** sch_path: @MAGIC_HISTORICO@/etapa13_20261124T062204Z_CMP4/diseno/inver.sch
.subckt inver input VDD GND out
*.PININFO input:I out:O VDD:B GND:B
XM1 out input GND GND sky130_fd_pr__nfet_01v8 L=0.15 W=0.42 nf=1 ad=0.1218 as=0.1218 pd=1.42 ps=1.42 nrd=0.69047619047619
+ nrs=0.69047619047619 sa=0 sb=0 sd=0 mult=1
XM2 out input VDD VDD sky130_fd_pr__pfet_01v8 L=0.15 W=0.42 nf=1 ad=0.1218 as=0.1218 pd=1.42 ps=1.42 nrd=0.69047619047619
+ nrs=0.69047619047619 sa=0 sb=0 sd=0 mult=1
.ends


* expanding   symbol:  XNOR2.sym # of pins=5
** sym_path: @MAGIC_HISTORICO@/etapa13_20261124T062204Z_CMP4/diseno/XNOR2.sym
** sch_path: @MAGIC_HISTORICO@/etapa13_20261124T062204Z_CMP4/diseno/XNOR2.sch
.subckt XNOR2 A B VDD GND Y
*.PININFO A:I B:I VDD:B GND:B Y:O
x1 A B VDD GND n1 NAND
x2 A n1 VDD GND n2 NAND
x3 B n1 VDD GND n3 NAND
x4 n2 n3 VDD GND xor_ab NAND
x5 xor_ab VDD GND Y inver
.ends


* expanding   symbol:  NAND.sym # of pins=5
** sym_path: @MAGIC_HISTORICO@/etapa13_20261124T062204Z_CMP4/diseno/NAND.sym
** sch_path: @MAGIC_HISTORICO@/etapa13_20261124T062204Z_CMP4/diseno/NAND.sch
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
