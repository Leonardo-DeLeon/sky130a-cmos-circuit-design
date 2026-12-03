drc off
gds contacts no
gds labels yes
gds lower yes
gds nodatestamp yes
gds undefined disallow
foreach cell {PREDEC_AB DEC38} {
    load $cell
    gds write $cell.gds
}
quit -noprompt
