drc off
load $env(MUX_CELL)
extract style
extract all
ext2spice lvs
ext2spice scale off
ext2spice -o $env(MUX_CELL)_lvs.spice
quit -noprompt
