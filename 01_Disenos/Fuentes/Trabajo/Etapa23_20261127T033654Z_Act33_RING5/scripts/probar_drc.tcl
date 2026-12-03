load RING5
select top cell
box [select bbox]
drc on
drc style drc(full)
drc check
drc catchup
set count [drc list count total]
puts "DRC_COUNT RING5 $count"
puts "DRC_DETAILS RING5 [drc listall why]"
if {$count != 0} {exit 1}
quit -noprompt
