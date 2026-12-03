"""Inspect and render the two GDSII views in KLayout."""
from collections import Counter
import hashlib
import json
from pathlib import Path
import pya

layers_required = {(64,20),(65,20),(66,20),(67,20),(67,44),(68,20),(68,44),(69,20),(69,44),(70,20)}
all_pins = {
    'INV': {'input','out','VDD','GND'},
    'AND2_COMPACT': {'A','B','Z','VDD','GND'},
    'PREDEC_AB': {'A','B','P0','P1','P2','P3','VDD','GND'},
    'DEC38': {'A','B','C','VDD','GND',*(f'Y{i}' for i in range(8))},
}
children = {'INV': {}, 'AND2_COMPACT': {}, 'PREDEC_AB': {'INV':2,'AND2_COMPACT':4},
            'DEC38': {'PREDEC_AB':1,'INV':1,'AND2_COMPACT':8}}
channels_expected = {'PREDEC_AB':28,'DEC38':78}
gds = Path(gds_path)
out = Path(report_path)
layout = pya.Layout()
layout.read(str(gds))
assert [cell.name for cell in layout.top_cells()]==[gds.stem], gds
top = layout.top_cell()
layers = {i:layout.get_info(i) for i in layout.layer_indexes()}
assert layers_required <= {(ln.layer,ln.datatype) for ln in layers.values()}
text_index, pin_index = layout.find_layer(69,5),layout.find_layer(69,16)
assert text_index is not None and pin_index is not None
details = {}
for cell in layout.each_cell():
    child_counts = Counter(layout.cell(inst.cell_index).name for inst in cell.each_inst())
    assert child_counts==children[cell.name], (cell.name,child_counts)
    pins = list(cell.shapes(pin_index).each())
    texts = [s.text for s in cell.shapes(text_index).each() if s.is_text()]
    port_map = {t.string:any(p.bbox().contains(t.trans.disp) for p in pins) for t in texts}
    assert set(port_map)==all_pins[cell.name] and all(port_map.values()), (cell.name,port_map)
    details[cell.name] = {
        'bbox_um': str(cell.dbbox()), 'instancias':child_counts, 'puertos_M2_69_16':port_map,
        'capas': {str(ln):cell.shapes(i).size() for i,ln in layers.items() if not cell.shapes(i).is_empty()},
    }
active = pya.Region(top.begin_shapes_rec(layout.find_layer(65,20)))
poly = pya.Region(top.begin_shapes_rec(layout.find_layer(66,20)))
n = (active & poly).merged().count()
assert n==channels_expected[top.name], n
app = pya.Application.instance()
window = app.main_window()
window.load_layout(str(gds),'',0)
view = window.current_view()
view.load_layer_props(layer_props)
view.add_missing_layers()
view.max_hier()
view.zoom_fit()
png = out.with_suffix('.png')
view.save_image(str(png),1840,720)
assert png.is_file() and png.stat().st_size>0
data = dict(top=top.name,klayout=app.version(),dbu_um=layout.dbu,canales_MOS=n,
            sha256=hashlib.sha256(gds.read_bytes()).hexdigest(),celdas=details,imagen=png.name)
out.write_text(json.dumps(data,indent=2,sort_keys=True)+'\n', encoding='utf-8')
print('KLAYOUT_PASS',top.name,len(details[top.name]['puertos_M2_69_16']),n,data['sha256'])
