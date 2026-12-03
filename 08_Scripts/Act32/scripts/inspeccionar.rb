include RBA
layout = Layout::new
layout.read($gds)
raise "Top inesperado" unless layout.top_cells.map(&:name) == ["OPAMP_2STAGE"] && layout.cells == 1
top = layout.top_cells.first
puts "TOP=#{top.name} DBU_UM=#{layout.dbu} BBOX_UM=#{top.bbox.to_dtype(layout.dbu)} CELDAS=#{layout.cells}"
labels = []
layout.layer_indices.each do |index|
  shapes = top.shapes(index)
  puts "CAPA #{layout.get_info(index)} FIGURAS=#{shapes.size}"
  shapes.each { |shape| labels << shape.text.string if shape.is_text? }
end
raise "Etiquetas inesperadas" unless labels.sort == %w[GND IREF N1 NX TAIL VDD VINN VINP VOUT]
raise "Se esperaban seis puertos M2 y un área MIM" unless top.shapes(layout.layer(69, 16)).size == 6 && top.shapes(layout.layer(89, 44)).size == 1
window = Application.instance.main_window
window.load_layout($gds, 0)
view = window.current_view
view.load_layer_props($lyp)
view.max_hier
view.zoom_fit
view.save_image($png, 1400, 840)
puts "KLAYOUT_WIN_OK #{labels.sort.join(',')}"
