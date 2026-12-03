drc off
load JK_FF
flatten JK_FF_RC
load JK_FF_RC
select top cell
box [select bbox]
extract style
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
ext2spice scale off
ext2spice cthresh 0
ext2spice rthresh 0
ext2spice extresist on
ext2spice -o JK_FF_RC.spice
quit -noprompt
