** sch_path: @MAGIC_HISTORICO@/etapa11_20261124T052902Z_RCA4/diseno/RCA4.sch
.subckt RCA4 A0 A1 A2 A3 B0 B1 B2 B3 Cin S0 S1 S2 S3 Cout VDD GND
*.PININFO A0:I A1:I A2:I A3:I B0:I B1:I B2:I B3:I Cin:I S0:O S1:O S2:O S3:O Cout:O VDD:B GND:B
xFA0 A0 B0 Cin S0 C1 VDD GND FULL_ADDER
xFA1 A1 B1 C1 S1 C2 VDD GND FULL_ADDER
xFA2 A2 B2 C2 S2 C3 VDD GND FULL_ADDER
xFA3 A3 B3 C3 S3 Cout VDD GND FULL_ADDER
.ends

* expanding   symbol:  FULL_ADDER.sym # of pins=7
** sym_path: @MAGIC_HISTORICO@/etapa11_20261124T052902Z_RCA4/diseno/FULL_ADDER.sym
** sch_path: @MAGIC_HISTORICO@/etapa11_20261124T052902Z_RCA4/diseno/FULL_ADDER.sch
.subckt FULL_ADDER A B Cin S Cout VDD GND
*.PININFO A:I B:I Cin:I S:O Cout:O VDD:B GND:B
x_ha1 A B S1 C1 VDD GND HALF_ADDER
x_ha2 S1 Cin S C2 VDD GND HALF_ADDER
x_or C1 C2 Cout VDD GND OR2
.ends


* expanding   symbol:  HALF_ADDER.sym # of pins=6
** sym_path: @MAGIC_HISTORICO@/etapa11_20261124T052902Z_RCA4/diseno/HALF_ADDER.sym
** sch_path: @MAGIC_HISTORICO@/etapa11_20261124T052902Z_RCA4/diseno/HALF_ADDER.sch
.subckt HALF_ADDER A B S C VDD GND
*.PININFO A:I B:I S:O C:O VDD:B GND:B
x_sum A B VDD GND S XOR2_CMOS
x_carry A B C VDD GND AND2_COMPACT
.ends


* expanding   symbol:  OR2.sym # of pins=5
** sym_path: @MAGIC_HISTORICO@/etapa11_20261124T052902Z_RCA4/diseno/OR2.sym
** sch_path: @MAGIC_HISTORICO@/etapa11_20261124T052902Z_RCA4/diseno/OR2.sch
.subckt OR2 A B Y VDD GND
*.PININFO A:I B:I Y:O VDD:B GND:B
xNOR A B NOR_OUT VDD GND NOR2_COMPACT
xINV NOR_OUT VDD GND Y inver
.ends


* expanding   symbol:  XOR2_CMOS.sym # of pins=5
** sym_path: @MAGIC_HISTORICO@/etapa11_20261124T052902Z_RCA4/diseno/XOR2_CMOS.sym
** sch_path: @MAGIC_HISTORICO@/etapa11_20261124T052902Z_RCA4/diseno/XOR2_CMOS.sch
.subckt XOR2_CMOS A B VDD GND Y
*.PININFO A:I B:I VDD:B GND:B Y:O
XM1 AN A VDD VDD sky130_fd_pr__pfet_01v8 L=0.3 W=2 nf=1 ad=0.58 as=0.58 pd=4.58 ps=4.58 nrd=0.145 nrs=0.145 sa=0 sb=0 sd=0 mult=1
XM2 AN A GND GND sky130_fd_pr__nfet_01v8 L=0.3 W=1 nf=1 ad=0.29 as=0.29 pd=2.58 ps=2.58 nrd=0.29 nrs=0.29 sa=0 sb=0 sd=0 mult=1
XM3 BN B VDD VDD sky130_fd_pr__pfet_01v8 L=0.3 W=2 nf=1 ad=0.58 as=0.58 pd=4.58 ps=4.58 nrd=0.145 nrs=0.145 sa=0 sb=0 sd=0 mult=1
XM4 BN B GND GND sky130_fd_pr__nfet_01v8 L=0.3 W=1 nf=1 ad=0.29 as=0.29 pd=2.58 ps=2.58 nrd=0.29 nrs=0.29 sa=0 sb=0 sd=0 mult=1
XM5 P A VDD VDD sky130_fd_pr__pfet_01v8 L=0.3 W=4 nf=1 ad=1.16 as=1.16 pd=8.58 ps=8.58 nrd=0.0725 nrs=0.0725 sa=0 sb=0 sd=0 mult=1
XM6 P B VDD VDD sky130_fd_pr__pfet_01v8 L=0.3 W=4 nf=1 ad=1.16 as=1.16 pd=8.58 ps=8.58 nrd=0.0725 nrs=0.0725 sa=0 sb=0 sd=0 mult=1
XM7 Y AN P VDD sky130_fd_pr__pfet_01v8 L=0.3 W=4 nf=1 ad=1.16 as=1.16 pd=8.58 ps=8.58 nrd=0.0725 nrs=0.0725 sa=0 sb=0 sd=0 mult=1
XM8 Y BN P VDD sky130_fd_pr__pfet_01v8 L=0.3 W=4 nf=1 ad=1.16 as=1.16 pd=8.58 ps=8.58 nrd=0.0725 nrs=0.0725 sa=0 sb=0 sd=0 mult=1
XM9 Y A N GND sky130_fd_pr__nfet_01v8 L=0.3 W=2 nf=1 ad=0.58 as=0.58 pd=4.58 ps=4.58 nrd=0.145 nrs=0.145 sa=0 sb=0 sd=0 mult=1
XM10 N B GND GND sky130_fd_pr__nfet_01v8 L=0.3 W=2 nf=1 ad=0.58 as=0.58 pd=4.58 ps=4.58 nrd=0.145 nrs=0.145 sa=0 sb=0 sd=0 mult=1
XM11 Y AN M GND sky130_fd_pr__nfet_01v8 L=0.3 W=2 nf=1 ad=0.58 as=0.58 pd=4.58 ps=4.58 nrd=0.145 nrs=0.145 sa=0 sb=0 sd=0 mult=1
XM12 M BN GND GND sky130_fd_pr__nfet_01v8 L=0.3 W=2 nf=1 ad=0.58 as=0.58 pd=4.58 ps=4.58 nrd=0.145 nrs=0.145 sa=0 sb=0 sd=0 mult=1
.ends


* expanding   symbol:  AND2_COMPACT.sym # of pins=5
** sym_path: @MAGIC_HISTORICO@/etapa11_20261124T052902Z_RCA4/diseno/AND2_COMPACT.sym
** sch_path: @MAGIC_HISTORICO@/etapa11_20261124T052902Z_RCA4/diseno/AND2_COMPACT.sch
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


* expanding   symbol:  NOR2_COMPACT.sym # of pins=5
** sym_path: @MAGIC_HISTORICO@/etapa11_20261124T052902Z_RCA4/diseno/NOR2_COMPACT.sym
** sch_path: @MAGIC_HISTORICO@/etapa11_20261124T052902Z_RCA4/diseno/NOR2_COMPACT.sch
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
** sym_path: @MAGIC_HISTORICO@/etapa11_20261124T052902Z_RCA4/diseno/inver.sym
** sch_path: @MAGIC_HISTORICO@/etapa11_20261124T052902Z_RCA4/diseno/inver.sch
.subckt inver input VDD GND out
*.PININFO input:I out:O VDD:B GND:B
XM1 out input GND GND sky130_fd_pr__nfet_01v8 L=0.15 W=0.42 nf=1 ad=0.1218 as=0.1218 pd=1.42 ps=1.42 nrd=0.69047619047619
+ nrs=0.69047619047619 sa=0 sb=0 sd=0 mult=1
XM2 out input VDD VDD sky130_fd_pr__pfet_01v8 L=0.15 W=0.42 nf=1 ad=0.1218 as=0.1218 pd=1.42 ps=1.42 nrd=0.69047619047619
+ nrs=0.69047619047619 sa=0 sb=0 sd=0 mult=1
.ends

.GLOBAL VDD
