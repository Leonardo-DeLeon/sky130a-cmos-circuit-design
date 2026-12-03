drc off
load DFF_MS
flatten DFF_MS_RC
load DFF_MS_RC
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
ext2spice -o DFF_MS_RC.spice
quit -noprompt
