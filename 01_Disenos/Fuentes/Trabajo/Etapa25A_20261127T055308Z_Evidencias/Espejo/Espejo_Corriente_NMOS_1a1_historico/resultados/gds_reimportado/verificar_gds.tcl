gds read @WINDOWS_HISTORICO@/Espejo_Corriente_NMOS/espejo_corriente.gds
load espejo_corriente
drc style drc(full)
drc check
drc catchup
puts "DRC_GDS_COUNT=[drc list count total]"
puts "DRC_GDS_DETAILS=[drc listall why]"
extract all
ext2spice lvs
ext2spice -o gds_extraido.spice
quit -noprompt
