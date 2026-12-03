package require Tk
foreach app [winfo interps] {
 if {[string match tkcon* $app]} {
  puts "$app: [send $app {info commands magic::quit}]"
  puts "slaves: [send $app {interp slaves}]"
 }
}
exit
