set top $::env(OP_TOP)
gds read "${top}.gds"
load $top
select top cell
box [select bbox]
drc on
drc style drc(full)
drc check
drc catchup
set count [drc list count total]
puts "DRC_COUNT GDS_$top $count"
puts "DRC_DETAILS GDS_$top [drc listall why]"
if {$count != 0} {exit 1}
extract all
ext2spice lvs
ext2spice scale off
ext2spice -o "${top}_gds_lvs.spice"
quit -noprompt
