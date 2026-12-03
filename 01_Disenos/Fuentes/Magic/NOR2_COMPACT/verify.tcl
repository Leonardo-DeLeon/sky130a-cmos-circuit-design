load NOR2_COMPACT
drc on
drc style drc(full)
select top cell
box values -1000 -1000 1000 1000
drc check
drc catchup
puts "DRC_COUNT=[drc list count total]"
puts "DRC_DETAILS=[drc listall why]"
drc why
if {[drc list count total] != 0} {exit 1}
save NOR2_COMPACT
extract all
ext2spice lvs
ext2spice
ext2spice cthresh 0
ext2spice -o NOR2_POST.spice
gds write NOR2_COMPACT.gds
quit -noprompt
