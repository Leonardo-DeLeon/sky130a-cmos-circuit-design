# Unidades internas de Magic: 5 nm. El INV se copia sin modificar desde la actividad 1.
proc rect {layer x0 y0 x1 y1} {
    box values "${x0}i" "${y0}i" "${x1}i" "${y1}i"
    paint $layer
}
proc square {layer x y half} {
    rect $layer [expr {$x-$half}] [expr {$y-$half}] [expr {$x+$half}] [expr {$y+$half}]
}
proc hwire {layer y a b half} {
    rect $layer [expr {min($a,$b)-$half}] [expr {$y-$half}] [expr {max($a,$b)+$half}] [expr {$y+$half}]
}
proc vwire {layer x a b half} {
    rect $layer [expr {$x-$half}] [expr {min($a,$b)-$half}] [expr {$x+$half}] [expr {max($a,$b)+$half}]
}
proc note {name layer x y {number 0}} {
    box values "[expr {$x-9}]i" "[expr {$y-9}]i" "[expr {$x+9}]i" "[expr {$y+9}]i"
    label $name center $layer
    if {$number != 0} {
        port make $number
        if {$name eq "OUT"} {
            port class output
            port use signal
        } else {
            port class inout
            if {$name eq "VDD"} {port use power} else {port use ground}
        }
    }
}
proc landing {x y} {
    square metal1 $x $y 42
    square metal2 $x $y 42
    square via1 $x $y 28
}

drc off
load RING5
set pitch 340
set xpos [list]
for {set i 0} {$i < 8} {incr i} {
    set x [expr {$i*$pitch}]
    lappend xpos $x
    box values "${x}i" 0i "${x}i" 0i
    getcell INV child 0i 0i
    identify [lindex {S1 S2 S3 S4 S5 BUF1 BUF2 BUF3} $i]
}
rect nwell -36 152 2562 450
hwire metal1 315 -90 2560 37
hwire metal1 -4 -90 2560 35
note VDD metal1 -90 315 1
note GND metal1 -90 -4 2

foreach x $xpos {
    set source [expr {$x+29}]
    foreach y {315 -4} {
        square locali $source $y 23
        square viali $source $y 17
    }
    set drain [expr {$x+117}]
    set junction [expr {$x+185}]
    square locali $drain 140 23
    square viali $drain 140 17
    hwire metal1 140 $drain $junction 34
}

# N1..N5: cada salida recorre M2 hasta la entrada del vecino inmediato.
# Las tres ramas del buffer reciben N5 y comparten OUT.
for {set i 0} {$i < 5} {incr i} {
    set from [expr {[lindex $xpos $i]+185}]
    set to [expr {[lindex $xpos [expr {$i+1}]]+73}]
    landing $from 140
    landing $to -113
    vwire metal2 $from 140 -218 25
    hwire metal2 -218 $from $to 25
    vwire metal2 $to -218 -113 25
    note N[expr {$i+1}] metal2 $from 100
}
# N5 retorna además a S1 en M3. OUT termina en M1 y solo lo maneja BUF.
set last [expr {[lindex $xpos 4]+185}]
foreach i {6 7} {
    set prev [expr {[lindex $xpos [expr {$i-1}]]+73}]
    set input [expr {[lindex $xpos $i]+73}]
    landing $input -113
    hwire metal2 -218 $prev $input 25
    vwire metal2 $input -218 -113 25
}
hwire metal1 140 [expr {[lindex $xpos 5]+117}] [expr {[lindex $xpos 7]+185}] 34
landing 73 -113
foreach x [list 73 $last] {
    vwire metal2 $x -113 -340 42
    square metal3 $x -340 45
    square via2 $x -340 30
}
hwire metal3 -340 73 $last 40
set out [expr {[lindex $xpos 7]+185}]
note OUT metal1 $out 140 3
save RING5
quit -noprompt
