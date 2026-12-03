drc off
set top $::env(CS_TOP)
load $top
gds contacts no
gds labels yes
gds lower yes
gds nodatestamp yes
gds undefined disallow
gds write "${top}.gds"
quit -noprompt
