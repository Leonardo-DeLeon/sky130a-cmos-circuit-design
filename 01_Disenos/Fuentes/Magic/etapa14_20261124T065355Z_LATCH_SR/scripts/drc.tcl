drc on
drc style drc(full)
set failed 0
foreach cell {NOR2_COMPACT LATCH_SR} {
    load $cell
    select top cell
    box [select bbox]
    drc check
    drc catchup
    set count [drc list count total]
    puts "DRC_COUNT $cell $count"
    if {$count != 0} {
        puts "DRC_DETAILS $cell [drc listall why]"
        set failed 1
    }
}
if {$failed} {exit 1}
quit -noprompt
