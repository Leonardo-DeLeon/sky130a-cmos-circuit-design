drc on
drc style drc(full)
drc style
set errors 0
foreach cell {INV AND2_COMPACT PREDEC_AB DEC38} {
    load $cell
    select top cell
    box [select bbox]
    drc check
    drc catchup
    set violations [drc list count total]
    puts "DRC_COUNT $cell $violations"
    if {$violations > 0} {
        puts "DRC_DETAILS $cell [drc listall why]"
        set errors 1
    }
}
if {$errors} {exit 1}
quit -noprompt
