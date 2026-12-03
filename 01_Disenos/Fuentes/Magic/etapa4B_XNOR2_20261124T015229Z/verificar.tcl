load XNOR2
select top cell
box [select bbox]
drc on
drc style drc(full)
drc check
drc catchup
puts "DRC_COUNT=[drc list count total]"
puts "DRC_DETAILS=[drc listall why]"
if {[drc list count total] != 0} {exit 1}
extract all
ext2spice lvs
ext2spice -o extraido_lvs.spice
ext2spice cthresh 0
ext2spice -o parasitos.spice
gds write XNOR2.gds
quit -noprompt
