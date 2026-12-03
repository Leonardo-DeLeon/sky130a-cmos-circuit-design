proc check {top tag} {
    load $top
    select top cell
    box [select bbox]
    drc on
    drc style drc(full)
    drc check
    drc catchup
    set count [drc list count total]
    puts "DRC_COUNT $tag $count"
    puts "DRC_DETAILS $tag [drc listall why]"
    if {$count != 0} {exit 1}
    drc off
}
gds read RING5.gds
check RING5 GDS_RING5
flatten -dotoplabels RING5_FLAT
check RING5_FLAT GDS_RING5_FLAT
save RING5_FLAT
extract all
ext2spice lvs
ext2spice merge none
ext2spice scale off
ext2spice -o RING5_gds_lvs.spice
quit -noprompt
