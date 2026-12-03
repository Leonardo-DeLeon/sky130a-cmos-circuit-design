include RBA
l = Layout::new
l.read($gds)
raise "Top o jerarquía inesperados" unless l.top_cells.map(&:name) == ["INV"] && l.cells == 1
c = l.top_cells.first
puts "TOP=#{c.name} DBU_UM=#{l.dbu} BBOX_UM=#{c.bbox.to_dtype(l.dbu)} CELDAS=#{l.cells}"
labels = []
l.layer_indices.sort.each do |i|
  shapes = c.shapes(i)
  puts "CAPA #{l.get_info(i)} FIGURAS=#{shapes.size}"
  shapes.each do |s|
    labels.push(s.text.string) if s.is_text?
    puts "ETIQUETA=#{s.text.string}" if s.is_text?
  end
end
raise "Puertos inesperados: #{labels}" unless labels.sort == ["GND", "VDD", "input", "out"]
mw = Application.instance.main_window
mw.load_layout($gds, 0)
v = mw.current_view
v.load_layer_props($lyp)
v.zoom_fit
v.save_image($png, 900, 750)
puts "KLAYOUT_INV_OK"
