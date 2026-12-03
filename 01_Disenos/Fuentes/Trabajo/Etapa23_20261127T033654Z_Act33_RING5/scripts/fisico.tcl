# Se conserva RING5 jerárquico. La vista plana deriva de la misma geometría y
# mantiene solo etiquetas del top para nombrar inequívocamente las redes RC.
load RING5
drc off
flatten -dotoplabels RING5_FLAT
load RING5_FLAT
save RING5_FLAT
select top cell
box [select bbox]
drc on
drc style drc(full)
drc check
drc catchup
set count [drc list count total]
puts "DRC_COUNT RING5_FLAT $count"
puts "DRC_DETAILS RING5_FLAT [drc listall why]"
if {$count != 0} {exit 1}
drc off
extract style
extract all
ext2spice lvs
ext2spice merge none
ext2spice scale off
ext2spice -o RING5_lvs.spice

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
ext2spice merge none
ext2spice scale off
ext2spice cthresh 0
ext2spice rthresh 0
ext2spice extresist on
ext2spice -o RING5_RC.spice
quit -noprompt
