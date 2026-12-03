# Coordenadas en unidades internas de 5 nm de Magic SKY130A.
proc rect {layer x0 y0 x1 y1} {
    box values "${x0}i" "${y0}i" "${x1}i" "${y1}i"
    paint $layer
}
proc vias_li_m1 {x y} {
    rect viali [expr {$x-17}] [expr {$y-17}] [expr {$x+17}] [expr {$y+17}]
}
proc row {active cut x y width} {
    set end [expr {$y+$width}]
    rect $active [expr {$x-50}] $y [expr {$x+50}] $end
    rect locali [expr {$x-32}] [expr {$y+10}] [expr {$x+32}] [expr {$end-10}]
    rect metal1 [expr {$x-37}] [expr {$y+5}] [expr {$x+37}] [expr {$end-5}]
    for {set cy [expr {$y+50}]} {$cy <= $end-50} {incr cy 80} {
        rect $cut [expr {$x-17}] [expr {$cy-17}] [expr {$x+17}] [expr {$cy+17}]
        vias_li_m1 $x $cy
    }
}
proc mos {kind y width} {
    set end [expr {$y+$width}]
    if {$kind eq "p"} {
        rect nwell -355 [expr {$y-135}] 385 [expr {$end+110}]
        set bulk nsubdiff
    } else {
        set bulk psubdiff
    }
    # Los lados de fuente y drenador quedan a x=-50 y x=250.
    rect "${kind}diff" -100 $y 300 $end
    rect poly 0 [expr {$y-150}] 200 [expr {$end+65}]
    row "${kind}diff" "${kind}diffc" -50 $y $width
    row "${kind}diff" "${kind}diffc" 250 $y $width
    row $bulk "${bulk}cont" -225 $y $width
    set cy [expr {$y+50}]
    rect metal1 -225 [expr {$cy-37}] -50 [expr {$cy+37}]
    set gate [expr {$y-95}]
    rect locali 60 [expr {$gate-40}] 140 [expr {$gate+40}]
    rect metal1 63 [expr {$gate-37}] 137 [expr {$gate+37}]
    rect polycont 83 [expr {$gate-17}] 117 [expr {$gate+17}]
    vias_li_m1 100 $gate
}
proc terminal {name idx class use x y} {
    box values "[expr {$x-15}]i" "[expr {$y-15}]i" "[expr {$x+15}]i" "[expr {$y+15}]i"
    label $name center metal1
    port make $idx
    port class $class
    port use $use
}
set top $::env(CS_TOP)
drc off
load $top
mos n 0 2000
if {$top eq "CS_TRIODE_LOAD"} {
    mos p 2400 470
    rect metal1 213 1940 287 2450
}
terminal VIN 1 input signal 100 -95
terminal VOUT 2 output signal 250 1000
terminal GND 3 inout ground -225 50
if {$top eq "CS_TRIODE_LOAD"} {
    terminal VDD 4 inout power -225 2450
    terminal VLOAD 5 input signal 100 2305
}
save $top
puts "CREATED $top"
quit -noprompt
