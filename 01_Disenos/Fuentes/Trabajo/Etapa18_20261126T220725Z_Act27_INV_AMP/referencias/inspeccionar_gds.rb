include RBA
l = Layout::new
l.read($gds)
tops = l.top_cells
raise 'Celda superior inesperada' unless tops.map(&:name) == [$top]
c = tops.first
puts "TOP=#{c.name} DBU_UM=#{l.dbu} BBOX_UM=#{c.bbox.to_dtype(l.dbu)} CELDAS=#{l.cells}"
l.layer_indices.sort.each do |i|
  shapes = c.shapes(i)
  puts "CAPA #{l.get_info(i)} FIGURAS=#{shapes.size}"
  shapes.each { |s| puts "ETIQUETA=#{s.text.string}" if s.is_text? }
end
