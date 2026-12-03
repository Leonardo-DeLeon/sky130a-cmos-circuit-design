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
# PMOS en nwell, un dedo. Canal x=0..400, y=0..1600.
rect nwell -170 -130 720 1700
rect pdiff -100 0 500 1600
rect poly 0 -155 400 1665
row pdiff pdiffc -50 0 1600
row pdiff pdiffc 450 0 1600
row nsubdiff nsubdiffcont 610 0 1600
# Tap p+ fuera del pozo. Las dos referencias quedan accesibles en M1.
row psubdiff psubdiffcont 850 0 1600
rect metal1 430 15 630 89
rect locali 160 -135 240 -55
rect metal1 163 -132 237 -58
rect polycont 183 -112 217 -78
vias_li_m1 200 -95
terminal VBIAS 1 input signal 200 -95
terminal VOUT 2 output signal -50 850
terminal VDD 3 inout power 610 850
terminal GND 4 inout ground 850 850
save $top
puts "CREATED $top"
quit -noprompt
