v {xschem version=3.4.8RC file_version=1.2}
G {}
K {}
V {}
S {}
E {}
T {OPAMP_1STAGE - BANCO DE PRUEBA} 80 40 0 0 0.5 0.5 {}
T {SKY130A | 1.8 V | TT | 27 C | W, L en um | Bulk NMOS=0; PMOS=VDD} 80 85 0 0 0.3 0.3 {}
C {sky130_fd_pr/pfet_01v8.sym} 400 220 0 0 {name=M3 W=20 L=1 nf=1 mult=1 ad=5.8 as=5.8 pd=40.58 ps=40.58 nrd=0.014499999999999999 nrs=0.014499999999999999 sa=0 sb=0 sd=0 model=pfet_01v8 spiceprefix=X}
N 310 220 380 220 {}
C {devices/lab_pin.sym} 310 220 0 0 {name=l10 sig_type=std_logic lab=NX}
N 420 220 460 220 {}
N 460 220 460 290 {}
C {devices/lab_pin.sym} 460 290 0 0 {name=l13 sig_type=std_logic lab=VDD}
C {sky130_fd_pr/pfet_01v8.sym} 800 220 0 0 {name=M4 W=20 L=1 nf=1 mult=1 ad=5.8 as=5.8 pd=40.58 ps=40.58 nrd=0.014499999999999999 nrs=0.014499999999999999 sa=0 sb=0 sd=0 model=pfet_01v8 spiceprefix=X}
N 710 220 780 220 {}
C {devices/lab_pin.sym} 710 220 0 0 {name=l16 sig_type=std_logic lab=NX}
N 820 220 860 220 {}
N 860 220 860 290 {}
C {devices/lab_pin.sym} 860 290 0 0 {name=l19 sig_type=std_logic lab=VDD}
N 420 150 820 150 {}
N 420 150 420 190 {}
N 820 150 820 190 {}
C {devices/lab_pin.sym} 620 150 0 0 {name=l23 sig_type=std_logic lab=VDD}
N 420 250 420 410 {}
C {devices/lab_pin.sym} 420 320 0 0 {name=l25 sig_type=std_logic lab=NX}
N 820 250 820 410 {}
C {devices/lab_pin.sym} 820 320 0 0 {name=l27 sig_type=std_logic lab=VOUT}
N 310 220 290 220 {}
N 290 220 290 320 {}
N 290 320 420 320 {}
C {sky130_fd_pr/nfet_01v8.sym} 400 440 0 0 {name=M1 W=10 L=1 nf=1 mult=1 ad=2.9 as=2.9 pd=20.58 ps=20.58 nrd=0.028999999999999998 nrs=0.028999999999999998 sa=0 sb=0 sd=0 model=nfet_01v8 spiceprefix=X}
N 310 440 380 440 {}
C {devices/lab_pin.sym} 310 440 0 0 {name=l33 sig_type=std_logic lab=VINP}
N 420 440 460 440 {}
N 460 440 460 510 {}
C {devices/lab_pin.sym} 460 510 0 0 {name=l36 sig_type=std_logic lab=0}
C {sky130_fd_pr/nfet_01v8.sym} 800 440 0 0 {name=M2 W=10 L=1 nf=1 mult=1 ad=2.9 as=2.9 pd=20.58 ps=20.58 nrd=0.028999999999999998 nrs=0.028999999999999998 sa=0 sb=0 sd=0 model=nfet_01v8 spiceprefix=X}
N 710 440 780 440 {}
C {devices/lab_pin.sym} 710 440 0 0 {name=l39 sig_type=std_logic lab=VINN}
N 820 440 860 440 {}
N 860 440 860 510 {}
C {devices/lab_pin.sym} 860 510 0 0 {name=l42 sig_type=std_logic lab=0}
N 420 470 420 560 {}
N 820 470 820 560 {}
N 420 560 820 560 {}
C {devices/lab_pin.sym} 620 560 0 0 {name=l46 sig_type=std_logic lab=TAIL}
C {sky130_fd_pr/nfet_01v8.sym} 600 650 0 0 {name=M5 W=10 L=2 nf=1 mult=1 ad=2.9 as=2.9 pd=20.58 ps=20.58 nrd=0.028999999999999998 nrs=0.028999999999999998 sa=0 sb=0 sd=0 model=nfet_01v8 spiceprefix=X}
N 510 650 580 650 {}
C {devices/lab_pin.sym} 510 650 0 0 {name=l49 sig_type=std_logic lab=VBIAS}
N 620 650 660 650 {}
N 660 650 660 720 {}
C {devices/lab_pin.sym} 660 720 0 0 {name=l52 sig_type=std_logic lab=0}
N 620 560 620 620 {}
N 620 680 620 750 {}
C {devices/lab_pin.sym} 620 750 0 0 {name=l55 sig_type=std_logic lab=0}
C {sky130_fd_pr/nfet_01v8.sym} 1100 650 0 0 {name=M6 W=5 L=2 nf=1 mult=1 ad=1.45 as=1.45 pd=10.58 ps=10.58 nrd=0.057999999999999996 nrs=0.057999999999999996 sa=0 sb=0 sd=0 model=nfet_01v8 spiceprefix=X}
N 1010 650 1080 650 {}
C {devices/lab_pin.sym} 1010 650 0 0 {name=l58 sig_type=std_logic lab=VBIAS}
N 1120 650 1160 650 {}
N 1160 650 1160 720 {}
C {devices/lab_pin.sym} 1160 720 0 0 {name=l61 sig_type=std_logic lab=0}
N 1120 680 1120 750 {}
C {devices/lab_pin.sym} 1120 750 0 0 {name=l63 sig_type=std_logic lab=0}
N 1120 530 1120 620 {}
C {devices/lab_pin.sym} 1120 550 0 0 {name=l65 sig_type=std_logic lab=VBIAS}
N 1010 650 990 650 {}
N 990 650 990 550 {}
N 990 550 1120 550 {}
C {devices/isource.sym} 1120 470 0 0 {name=IREF value="20u"}
N 1120 410 1120 440 {}
C {devices/lab_pin.sym} 1120 410 0 0 {name=l71 sig_type=std_logic lab=VDD}
N 1120 500 1120 530 {}
C {devices/lab_pin.sym} 1120 530 0 0 {name=l73 sig_type=std_logic lab=VBIAS}
C {devices/vsource.sym} 140 220 0 0 {name=VDD value="1.8"}
N 140 160 140 190 {}
C {devices/lab_pin.sym} 140 160 0 0 {name=l76 sig_type=std_logic lab=VDD}
N 140 250 140 280 {}
C {devices/lab_pin.sym} 140 280 0 0 {name=l78 sig_type=std_logic lab=0}
C {devices/capa.sym} 1120 220 0 0 {name=CL value="1p"}
N 1120 160 1120 190 {}
C {devices/lab_pin.sym} 1120 160 0 0 {name=l81 sig_type=std_logic lab=VOUT}
N 1120 250 1120 280 {}
C {devices/lab_pin.sym} 1120 280 0 0 {name=l83 sig_type=std_logic lab=0}
C {devices/vsource.sym} 140 430 0 0 {name=VCM value="1.1"}
N 140 370 140 400 {}
C {devices/lab_pin.sym} 140 370 0 0 {name=l86 sig_type=std_logic lab=VCM}
N 140 460 140 490 {}
C {devices/lab_pin.sym} 140 490 0 0 {name=l88 sig_type=std_logic lab=0}
C {devices/vsource.sym} 140 650 0 0 {name=VDIFF value="DC 0.002882499695 AC 1 SIN(0.002882499695 0.00005 1k)"}
N 140 590 140 620 {}
C {devices/lab_pin.sym} 140 590 0 0 {name=l91 sig_type=std_logic lab=VDIFF}
N 140 680 140 710 {}
C {devices/lab_pin.sym} 140 710 0 0 {name=l93 sig_type=std_logic lab=0}
C {devices/vcvs.sym} 300 960 0 0 {name=EPLUS value=0.5}
N 300 900 300 930 {}
C {devices/lab_pin.sym} 300 900 0 0 {name=l96 sig_type=std_logic lab=VINP}
N 300 990 300 1020 {}
C {devices/lab_pin.sym} 300 1020 0 0 {name=l98 sig_type=std_logic lab=VCM}
N 200 940 260 940 {}
C {devices/lab_pin.sym} 200 940 0 0 {name=l100 sig_type=std_logic lab=VDIFF}
N 200 980 260 980 {}
C {devices/lab_pin.sym} 200 980 0 0 {name=l102 sig_type=std_logic lab=0}
C {devices/vcvs.sym} 800 960 0 0 {name=EMINUS value=-0.5}
N 800 900 800 930 {}
C {devices/lab_pin.sym} 800 900 0 0 {name=l105 sig_type=std_logic lab=VINN}
N 800 990 800 1020 {}
C {devices/lab_pin.sym} 800 1020 0 0 {name=l107 sig_type=std_logic lab=VCM}
N 700 940 760 940 {}
C {devices/lab_pin.sym} 700 940 0 0 {name=l109 sig_type=std_logic lab=VDIFF}
N 700 980 760 980 {}
C {devices/lab_pin.sym} 700 980 0 0 {name=l111 sig_type=std_logic lab=0}
T {Fuentes de PRUEBA: VINP=VCM+VDIFF/2; VINN=VCM-VDIFF/2} 80 860 0 0 0.3 0.3 {}
T {M1/M2: par diferencial | M3/M4: espejo PMOS
M5: corriente de cola | M6 + IREF: referencia
VINP y VINN: excitacion diferencial simetrica, VCM=1.1 V} 400 790 0 0 0.3 0.3 {}
C {devices/code.sym} 1400 150 0 0 {name=SIMULATION only_toplevel=false value=".lib /usr/local/share/pdk/sky130A/libs.tech/ngspice/sky130.lib.spice tt
.temp 27
.control
set noaskquit
set wr_singlescale
set wr_vecnames
set numdgt=12
save all
op
print all > operating_nodes.txt
print @m.xm1.msky130_fd_pr__nfet_01v8[id] >> operating_mos.txt
print @m.xm1.msky130_fd_pr__nfet_01v8[gm] >> operating_mos.txt
print @m.xm1.msky130_fd_pr__nfet_01v8[gds] >> operating_mos.txt
print @m.xm1.msky130_fd_pr__nfet_01v8[gmbs] >> operating_mos.txt
print @m.xm1.msky130_fd_pr__nfet_01v8[vth] >> operating_mos.txt
print @m.xm1.msky130_fd_pr__nfet_01v8[vdsat] >> operating_mos.txt
print @m.xm1.msky130_fd_pr__nfet_01v8[vgs] >> operating_mos.txt
print @m.xm1.msky130_fd_pr__nfet_01v8[vds] >> operating_mos.txt
print @m.xm1.msky130_fd_pr__nfet_01v8[vbs] >> operating_mos.txt
print @m.xm2.msky130_fd_pr__nfet_01v8[id] >> operating_mos.txt
print @m.xm2.msky130_fd_pr__nfet_01v8[gm] >> operating_mos.txt
print @m.xm2.msky130_fd_pr__nfet_01v8[gds] >> operating_mos.txt
print @m.xm2.msky130_fd_pr__nfet_01v8[gmbs] >> operating_mos.txt
print @m.xm2.msky130_fd_pr__nfet_01v8[vth] >> operating_mos.txt
print @m.xm2.msky130_fd_pr__nfet_01v8[vdsat] >> operating_mos.txt
print @m.xm2.msky130_fd_pr__nfet_01v8[vgs] >> operating_mos.txt
print @m.xm2.msky130_fd_pr__nfet_01v8[vds] >> operating_mos.txt
print @m.xm2.msky130_fd_pr__nfet_01v8[vbs] >> operating_mos.txt
print @m.xm3.msky130_fd_pr__pfet_01v8[id] >> operating_mos.txt
print @m.xm3.msky130_fd_pr__pfet_01v8[gm] >> operating_mos.txt
print @m.xm3.msky130_fd_pr__pfet_01v8[gds] >> operating_mos.txt
print @m.xm3.msky130_fd_pr__pfet_01v8[gmbs] >> operating_mos.txt
print @m.xm3.msky130_fd_pr__pfet_01v8[vth] >> operating_mos.txt
print @m.xm3.msky130_fd_pr__pfet_01v8[vdsat] >> operating_mos.txt
print @m.xm3.msky130_fd_pr__pfet_01v8[vgs] >> operating_mos.txt
print @m.xm3.msky130_fd_pr__pfet_01v8[vds] >> operating_mos.txt
print @m.xm3.msky130_fd_pr__pfet_01v8[vbs] >> operating_mos.txt
print @m.xm4.msky130_fd_pr__pfet_01v8[id] >> operating_mos.txt
print @m.xm4.msky130_fd_pr__pfet_01v8[gm] >> operating_mos.txt
print @m.xm4.msky130_fd_pr__pfet_01v8[gds] >> operating_mos.txt
print @m.xm4.msky130_fd_pr__pfet_01v8[gmbs] >> operating_mos.txt
print @m.xm4.msky130_fd_pr__pfet_01v8[vth] >> operating_mos.txt
print @m.xm4.msky130_fd_pr__pfet_01v8[vdsat] >> operating_mos.txt
print @m.xm4.msky130_fd_pr__pfet_01v8[vgs] >> operating_mos.txt
print @m.xm4.msky130_fd_pr__pfet_01v8[vds] >> operating_mos.txt
print @m.xm4.msky130_fd_pr__pfet_01v8[vbs] >> operating_mos.txt
print @m.xm5.msky130_fd_pr__nfet_01v8[id] >> operating_mos.txt
print @m.xm5.msky130_fd_pr__nfet_01v8[gm] >> operating_mos.txt
print @m.xm5.msky130_fd_pr__nfet_01v8[gds] >> operating_mos.txt
print @m.xm5.msky130_fd_pr__nfet_01v8[gmbs] >> operating_mos.txt
print @m.xm5.msky130_fd_pr__nfet_01v8[vth] >> operating_mos.txt
print @m.xm5.msky130_fd_pr__nfet_01v8[vdsat] >> operating_mos.txt
print @m.xm5.msky130_fd_pr__nfet_01v8[vgs] >> operating_mos.txt
print @m.xm5.msky130_fd_pr__nfet_01v8[vds] >> operating_mos.txt
print @m.xm5.msky130_fd_pr__nfet_01v8[vbs] >> operating_mos.txt
print @m.xm6.msky130_fd_pr__nfet_01v8[id] >> operating_mos.txt
print @m.xm6.msky130_fd_pr__nfet_01v8[gm] >> operating_mos.txt
print @m.xm6.msky130_fd_pr__nfet_01v8[gds] >> operating_mos.txt
print @m.xm6.msky130_fd_pr__nfet_01v8[gmbs] >> operating_mos.txt
print @m.xm6.msky130_fd_pr__nfet_01v8[vth] >> operating_mos.txt
print @m.xm6.msky130_fd_pr__nfet_01v8[vdsat] >> operating_mos.txt
print @m.xm6.msky130_fd_pr__nfet_01v8[vgs] >> operating_mos.txt
print @m.xm6.msky130_fd_pr__nfet_01v8[vds] >> operating_mos.txt
print @m.xm6.msky130_fd_pr__nfet_01v8[vbs] >> operating_mos.txt
write op.raw all
dc VDIFF -0.01 0.01 0.00002
wrdata dc.tsv v(vinp) v(vinn) v(vout)
ac dec 100 1 1G
let gain = v(vout)/(v(vinp)-v(vinn))
let gain_db = db(gain)
let phase_deg = 180/PI*cph(gain)
wrdata ac.tsv gain_db phase_deg
write ac.raw all
meas ac gain_1k FIND gain_db AT=1k
if $?batchmode
echo Graficas omitidas en modo batch
else
plot gain_db xlog
plot phase_deg xlog
end
tran 0.2u 5m 0 0.2u
let input = v(vinp)-v(vinn)
wrdata tran.tsv input v(vout)
write tran.raw all
meas tran input_pp PP input FROM=2m TO=5m
meas tran output_pp PP v(vout) FROM=2m TO=5m
let av_pp = output_pp/input_pp
print av_pp
fourier 1k v(vout)
if $?batchmode
echo Graficas omitidas en modo batch
else
plot input v(vout)
end
.endc
"}
T {SIMULATION: doble clic para editar
.op + barrido DC + .ac + .tran
Graficas automaticas en modo interactivo
Datos y medidas guardados en esta carpeta} 1400 270 0 0 0.3 0.3 {}
