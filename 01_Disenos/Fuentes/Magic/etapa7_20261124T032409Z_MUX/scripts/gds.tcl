drc off
gds contacts no
gds labels yes
gds lower yes
gds nodatestamp yes
gds undefined disallow
foreach cell {MUX2 MUX4} {
    load $cell
    gds write $cell.gds
}
quit -noprompt
