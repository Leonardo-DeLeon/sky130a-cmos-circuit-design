** sch_path: /tmp/sky130_25d_20261127T192001Z/Validacion con espacio/DEC38/diseno/DEC38.sch
.subckt DEC38 A B C Y0 Y1 Y2 Y3 Y4 Y5 Y6 Y7 VDD GND
*.PININFO A:I B:I C:I Y0:O Y1:O Y2:O Y3:O Y4:O Y5:O Y6:O Y7:O VDD:B GND:B
x_ab A B P0 P1 P2 P3 VDD GND PREDEC_AB
x_inv_c C VDD GND CN inver
x_y0 P0 CN Y0 VDD GND AND2_COMPACT
x_y1 P0 C Y1 VDD GND AND2_COMPACT
x_y2 P1 CN Y2 VDD GND AND2_COMPACT
x_y3 P1 C Y3 VDD GND AND2_COMPACT
x_y4 P2 CN Y4 VDD GND AND2_COMPACT
x_y5 P2 C Y5 VDD GND AND2_COMPACT
x_y6 P3 CN Y6 VDD GND AND2_COMPACT
x_y7 P3 C Y7 VDD GND AND2_COMPACT
.ends

* expanding   symbol:  PREDEC_AB.sym # of pins=8
** sym_path: /tmp/sky130_25d_20261127T192001Z/Validacion con espacio/DEC38/diseno/PREDEC_AB.sym
** sch_path: /tmp/sky130_25d_20261127T192001Z/Validacion con espacio/DEC38/diseno/PREDEC_AB.sch
.subckt PREDEC_AB A B P0 P1 P2 P3 VDD GND
*.PININFO A:I B:I P0:O P1:O P2:O P3:O VDD:B GND:B
x_inv_a A VDD GND AN inver
x_inv_b B VDD GND BN inver
x_p0 AN BN P0 VDD GND AND2_COMPACT
x_p1 AN B P1 VDD GND AND2_COMPACT
x_p2 A BN P2 VDD GND AND2_COMPACT
x_p3 A B P3 VDD GND AND2_COMPACT
.ends


* expanding   symbol:  inver.sym # of pins=4
** sym_path: /tmp/sky130_25d_20261127T192001Z/Validacion con espacio/DEC38/diseno/inver.sym
** sch_path: /tmp/sky130_25d_20261127T192001Z/Validacion con espacio/DEC38/diseno/inver.sch
.subckt inver input VDD GND out
*.PININFO input:I out:O VDD:B GND:B
XM1 out input GND GND sky130_fd_pr__nfet_01v8 L=0.15 W=0.42 nf=1 ad=0.1218 as=0.1218 pd=1.42 ps=1.42 nrd=0.69047619047619
+ nrs=0.69047619047619 sa=0 sb=0 sd=0 mult=1
XM2 out input VDD VDD sky130_fd_pr__pfet_01v8 L=0.15 W=0.42 nf=1 ad=0.1218 as=0.1218 pd=1.42 ps=1.42 nrd=0.69047619047619
+ nrs=0.69047619047619 sa=0 sb=0 sd=0 mult=1
.ends


* expanding   symbol:  AND2_COMPACT.sym # of pins=5
** sym_path: /tmp/sky130_25d_20261127T192001Z/Validacion con espacio/DEC38/diseno/AND2_COMPACT.sym
** sch_path: /tmp/sky130_25d_20261127T192001Z/Validacion con espacio/DEC38/diseno/AND2_COMPACT.sch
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

.GLOBAL VDD
