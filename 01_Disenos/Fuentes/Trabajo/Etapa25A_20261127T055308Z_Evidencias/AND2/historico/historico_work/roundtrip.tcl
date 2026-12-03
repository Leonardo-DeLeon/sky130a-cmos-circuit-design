gds read @WINDOWS_HISTORICO@/AND2_SKY130/AND2_COMPACT.gds
load AND2_COMPACT
select top cell
box
puts "BBOX=[box values]"
box values -1000 -1000 1000 1000
drc on
drc style drc(full)
drc check
drc catchup
puts "GDS_DRC_COUNT=[drc list count total]"
puts "GDS_DRC_DETAILS=[drc listall why]"
extract all
ext2spice lvs
ext2spice
quit -noprompt
