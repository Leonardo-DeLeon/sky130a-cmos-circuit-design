load XOR2_NAND
select top cell
box [select bbox]
drc on
drc style drc(full)
drc check
drc catchup
puts "DRC_COUNT=[drc list count total]"
puts "DRC_DETAILS=[drc listall why]"
puts "BBOX=[box values]"
save XOR2_NAND
extract all
ext2spice lvs
ext2spice
ext2spice cthresh 0
ext2spice -o XOR2_NAND_POST.spice
gds write XOR2_NAND.gds
quit -noprompt
