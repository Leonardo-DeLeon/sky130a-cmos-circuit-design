# Se carga al iniciar una sesión de banco. Las ventanas de consulta conservan su configuración.
set_sim_defaults
set sim(spice,default) 2
set sim(spice,2,name) {Ngspice batch · SKY130A}
set sim(spice,2,cmd) {[list $::env(SKY130_PYTHON) $::env(SKY130_GUI) --simulate $N]}
set sim(spice,2,fg) 0
set sim(spice,2,st) 0

proc sky130_simulate_done {schematic window} {
    global execute
    set status $execute(exitcode,last)
    if {[xschem get current_win_path] eq $window && [xschem get schname] eq $schematic} {
        xschem raw_clear
        xschem redraw
    }
    if {$status != 0} {
        set message [string trim "$execute(data,last)\n$execute(error,last)"]
        puts stderr $message
    }
    if {[info commands sky130_gui_check_done] ne {}} {
        sky130_gui_check_done $status
        return
    }
    if {$status != 0} {
        tk_messageBox -parent [xschem get topwindow] -icon error -type ok \
            -title {Simulación SKY130A} -message $message
    }
}

# Xschem 3.4.8RC acepta un callback en el botón nativo Simulate.
set sky130_window [xschem get top_path]
if {[info procs simulate_from_button] ne {} &&
    [lsearch -exact [info args simulate_from_button] callback] >= 0} {
    $sky130_window.menubar entryconfigure Simulate -command {
        simulate_from_button [list sky130_simulate_done [xschem get schname] [xschem get current_win_path]]
    }
}
if {[info exists env(SKY130_GUI_CHECK)]} {source $env(SKY130_GUI_CHECK)}
