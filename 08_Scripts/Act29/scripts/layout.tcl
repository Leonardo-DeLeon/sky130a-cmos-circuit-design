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
# Ambas filas comparten una columna de taps p+ y una columna VOUT.
# El parámetro left cambia con L manteniendo fija la difusión derecha.
proc nfet {y width left gate} {
    set end [expr {$y+$width}]
    rect ndiff [expr {$left-100}] $y 300 $end
    rect poly $left [expr {$y-150}] 200 [expr {$end+65}]
    row ndiff ndiffc [expr {$left-50}] $y $width
    row ndiff ndiffc 250 $y $width
    row psubdiff psubdiffcont -225 $y $width
    set cy [expr {$y-95}]
    rect locali [expr {$gate-40}] [expr {$cy-40}] [expr {$gate+40}] [expr {$cy+40}]
    rect metal1 [expr {$gate-37}] [expr {$cy-37}] [expr {$gate+37}] [expr {$cy+37}]
    rect polycont [expr {$gate-17}] [expr {$cy-17}] [expr {$gate+17}] [expr {$cy+17}]
    vias_li_m1 $gate $cy
}
proc terminal {name idx class use x y} {
    box values "[expr {$x-15}]i" "[expr {$y-15}]i" "[expr {$x+15}]i" "[expr {$y+15}]i"
    label $name center metal1
    port make $idx
    port class $class
    port use $use
}
set top $::env(SF_TOP)
drc off
load $top
nfet 0 800 0 100
nfet 1280 1600 100 140
rect metal1 -225 13 -50 87
rect metal1 -262 740 -188 1330
rect metal1 213 740 287 1330
terminal VIN 1 input signal 140 1185
terminal VOUT 2 output signal 250 1000
terminal GND 3 inout ground -225 50
terminal VDD 4 inout power 50 1330
terminal VBIAS 5 input signal 100 -95
save $top
puts "CREATED $top"
quit -noprompt
