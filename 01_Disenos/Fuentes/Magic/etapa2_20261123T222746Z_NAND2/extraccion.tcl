load NAND2
select top cell
extract all
ext2spice lvs
ext2spice -o extraido_lvs.spice
ext2spice cthresh 0
ext2spice -o parasitos.spice
gds write NAND2.gds
quit -noprompt
