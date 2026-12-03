include RBA
layout = Layout::new
layout.read($gds)
top = layout.top_cell
raise "Top o jerarquía incorrectos" unless top.name == "RING5" && top.each_inst.to_a.length == 8
puts "KLAYOUT_WINDOWS_OK #{top.name}, #{layout.cells} celdas, #{top.bbox}"
