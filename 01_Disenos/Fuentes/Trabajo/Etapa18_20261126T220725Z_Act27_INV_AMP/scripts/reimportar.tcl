gds read INV.gds
load INV
select top cell
box [select bbox]
drc on
drc style drc(full)
drc check
drc catchup
set count [drc list count total]
puts "DRC_COUNT GDS_INV $count"
puts "DRC_DETAILS GDS_INV [drc listall why]"
if {$count != 0} {exit 1}
extract all
ext2spice lvs
ext2spice scale off
ext2spice -o INV_gds_lvs.spice
quit -noprompt
