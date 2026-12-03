set top $::env(OP_TOP)
load $top
select top cell
box [select bbox]
drc on
drc style drc(full)
drc check
drc catchup
set count [drc list count total]
puts "DRC_COUNT $top $count"
puts "DRC_DETAILS $top [drc listall why]"
if {$count != 0} {exit 1}
drc off
extract style
extract all
ext2spice lvs
ext2spice scale off
ext2spice -o "${top}_lvs.spice"

extract do capacitance
extract do coupling
extract do resistance
extract all
extresist extout on
extresist simplify on
extresist threshold 0
extresist minresist 0
extresist mindelay 0
extresist all
extresist stats
ext2spice lvs
ext2spice scale off
ext2spice cthresh 0
ext2spice rthresh 0
ext2spice extresist on
ext2spice -o "${top}_RC.spice"
quit -noprompt
