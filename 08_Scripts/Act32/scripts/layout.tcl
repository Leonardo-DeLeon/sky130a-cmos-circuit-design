# Geometría SKY130A en unidades internas de 5 nm.
proc rect {layer x0 y0 x1 y1} {
    box values "${x0}i" "${y0}i" "${x1}i" "${y1}i"
    paint $layer
}
proc square {layer x y half} {
    rect $layer [expr {$x-$half}] [expr {$y-$half}] [expr {$x+$half}] [expr {$y+$half}]
}
proc vertical {layer x y0 y1 half} {
    rect $layer [expr {$x-$half}] $y0 [expr {$x+$half}] $y1
}
proc horizontal {layer y x0 x1 half} {
    rect $layer $x0 [expr {$y-$half}] $x1 [expr {$y+$half}]
}
# Cada terminal sube a M2 en un cruce distinto de las pistas horizontales.
array set bus {GND -380 VDD -600 TAIL -820 NX -1040 N1 -1260 VINP -1480 VINN -1700 IREF -1920 VOUT -2140}
proc wire_terminal {x y net} {
    global bus
    set by $bus($net)
    vertical metal1 $x [expr {$by-46}] $y 46
    square via1 $x $by 33
}
proc contacted_column {active cut x h} {
    vertical $active $x 0 $h 50
    vertical locali $x 10 [expr {$h-10}] 32
    vertical metal1 $x -15 [expr {$h-5}] 46
    for {set cy 50} {$cy <= $h-50} {incr cy 80} {
        square $cut $x $cy 17
        square viali $x $cy 17
    }
}
proc gate_contact {x y} {
    square locali $x $y 40
    square metal1 $x $y 46
    square polycont $x $y 17
    square viali $x $y 17
}
proc transistor {type x w l drain gate source bulk} {
    set dg [expr {$x+$l}]
    set xc [expr {$x+$l/2}]
    set xd [expr {$x-50}]
    set xs [expr {$dg+50}]
    set xb [expr {$dg+210}]
    if {$type eq "p"} {
        rect nwell [expr {$x-170}] -120 [expr {$xb+120}] [expr {$w+105}]
        set active pdiff
        set cut pdiffc
        set tap nsubdiff
        set tapcut nsubdiffcont
    } else {
        set active ndiff
        set cut ndiffc
        set tap psubdiff
        set tapcut psubdiffcont
    }
    rect $active [expr {$x-100}] 0 [expr {$dg+100}] $w
    rect poly $x -150 $dg [expr {$w+65}]
    contacted_column $active $cut $xd $w
    contacted_column $active $cut $xs $w
    contacted_column $tap $tapcut $xb $w
    gate_contact $xc -95
    wire_terminal $xd 25 $drain
    wire_terminal $xs 25 $source
    wire_terminal $xb 25 $bulk
    wire_terminal $xc -75 $gate
    if {$w >= 2400} {
        # Segundo contacto de puerta para los dedos largos, en M1 paralelo al canal.
        set y [expr {$w+95}]
        rect poly $x [expr {$w+65}] $dg [expr {$w+150}]
        gate_contact $xc $y
        vertical metal1 $xc -98 $y 46
    }
}
proc port_at {name idx direction usage x y} {
    box values "[expr {$x-15}]i" "[expr {$y-15}]i" "[expr {$x+15}]i" "[expr {$y+15}]i"
    label $name center metal2
    port make $idx
    port class $direction
    port use $usage
}
drc off
load $::env(OP_TOP)
# ABBA con paso constante. Los dos grupos comparten orientación.
transistor n 0    400  200 NX VINN TAIL GND
transistor n 1000 400  200 N1 VINP TAIL GND
transistor n 2000 400  200 N1 VINP TAIL GND
transistor n 3000 400  200 NX VINN TAIL GND
transistor p 4400 600  200 NX NX VDD VDD
transistor p 5600 600  200 N1 NX VDD VDD
transistor p 6800 600  200 N1 NX VDD VDD
transistor p 8000 600  200 NX NX VDD VDD
transistor n 9300 800  400 TAIL IREF GND GND
transistor n 10400 400 400 IREF IREF GND GND
transistor n 11500 2400 400 VOUT IREF GND GND
transistor p 12800 7200 200 VOUT N1 VDD VDD

# Pistas M2 desde el primer hasta el último terminal de cada red.
foreach {name left right} {
    GND 350 12190 VDD 4600 13270 TAIL 190 9310 NX -110 8170
    N1 890 19170 VINP 1030 2170 VINN 30 3170 IREF 9430 11770 VOUT 11380 13970
} {
    set half [expr {$name in {GND VDD} ? 65 : 50}]
    horizontal metal2 $bus($name) $left $right $half
}
foreach {net idx direction usage x} {
    VINP 1 input signal 1600 VINN 2 input signal 500
    VOUT 3 output signal 12500 VDD 4 inout power 7050
    GND 5 inout ground 4050 IREF 6 inout signal 10600
} {
    port_at $net $idx $direction $usage $x $bus($net)
}
# Referencias internas para medidas RC. Son etiquetas, no puertos.
foreach {net x} {NX 4300 N1 13700 TAIL 4300} {
    set y $bus($net)
    box values "${x}i" "${y}i" "${x}i" "${y}i"
    label $net center metal2
}
# Placa superior en N1. Placa inferior M3 en VOUT.
rect metal3 14400 -65 18930 4470
rect mimcap 14465 0 18865 4400
vertical metal3 13905 [expr {$bus(VOUT)-49}] 200 54
horizontal metal3 145 13851 14420 55
square via2 13905 $bus(VOUT) 36
square mimcc 18680 160 40
horizontal metal4 160 18630 19123 50
vertical metal4 19100 [expr {$bus(N1)-51}] 211 51
square via3 19100 $bus(N1) 40
square metal3 19100 $bus(N1) 54
square via2 19100 $bus(N1) 36
save $::env(OP_TOP)
quit -noprompt
