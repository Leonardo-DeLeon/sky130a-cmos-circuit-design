load espejo_corriente
drc on
drc style drc(full)
select top cell
box values -1000 -1000 3000 2000
drc check
drc catchup
puts "DRC_COUNT=[drc list count total]"
puts "DRC_DETAILS=[drc listall why]"
save espejo_corriente
extract all
ext2spice lvs
ext2spice -o espejo_corriente_extraido.spice
ext2spice cthresh 0
ext2spice -o espejo_corriente_post.spice
gds write espejo_corriente.gds
quit -noprompt
