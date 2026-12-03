load AND2_COMPACT
select top cell
box
view
after 1200 {
 render3d AND2_COMPACT
 .render.magic cutbox none
 set Opts(cutbox) 0
 .render.magic view 55 0 35
 wm geometry .render 620x580+220+90
 frame .render.controls
 pack .render.controls -side top -before .render.magic -fill x
 foreach {name label cmd} {
  iso Perspectiva {.render.magic view 55 0 35}
  top Superior {.render.magic view 0 0 0}
  side Lateral {.render.magic view 75 0 0}
  zin Acercar {set q [.render.magic zoom]; .render.magic zoom [expr {[lindex $q 0]*1.2}] [lindex $q 1]}
  zout Alejar {set q [.render.magic zoom]; .render.magic zoom [expr {[lindex $q 0]/1.2}] [lindex $q 1]}
 } {
  button .render.controls.$name -text $label -command $cmd
  pack .render.controls.$name -side left -padx 4 -pady 4
 }
 set f [open view3d_state.txt w]; puts $f "scroll=[.render.magic scroll] zoom=[.render.magic zoom]"; close $f
 raise .render

}
