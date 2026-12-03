drc off
load $env(TOP_CELL)
extract style
extract all
ext2spice lvs
ext2spice scale off
ext2spice -o $env(TOP_CELL)_lvs.spice
quit -noprompt
