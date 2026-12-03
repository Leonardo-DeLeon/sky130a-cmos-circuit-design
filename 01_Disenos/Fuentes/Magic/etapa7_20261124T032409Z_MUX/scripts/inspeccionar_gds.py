"""KLayout macro for hierarchy, port markers, mask layers and rendering."""
from collections import Counter
import hashlib
import json
from pathlib import Path
import pya

expected_children = {'MUX4': {'MUX2': 3}, 'MUX2': {'INV': 1, 'NAND2': 3}, 'INV': {}, 'NAND2': {}}
expected_ports = {
    'MUX4': {'D0', 'D1', 'D2', 'D3', 'S0', 'S1', 'Y', 'VDD', 'GND'},
    'MUX2': {'D0', 'D1', 'S', 'Y', 'VDD', 'GND'},
    'INV': {'input', 'out', 'VDD', 'GND'},
    'NAND2': {'A', 'B', 'Z', 'VDD', 'GND'},
}
transistors = {'MUX2': 14, 'MUX4': 42}
gds = Path(gds_path)
report = Path(report_path)
layout = pya.Layout()
layout.read(str(gds))
tops = [cell.name for cell in layout.top_cells()]
assert tops == [gds.stem], tops
top = layout.top_cell()
with_mask = {(64,20), (65,20), (66,20), (67,20), (67,44), (68,20),
             (68,44), (69,20), (69,44), (70,20)}
available = {(layout.get_info(i).layer, layout.get_info(i).datatype) for i in layout.layer_indexes()}
assert with_mask <= available, with_mask - available
all_cells = {}
text_idx = layout.find_layer(69, 5)
port_idx = layout.find_layer(69, 16)
assert text_idx is not None and port_idx is not None
for cell in layout.each_cell():
    children = Counter(layout.cell(inst.cell_index).name for inst in cell.each_inst())
    assert children == expected_children[cell.name], (cell.name, children)
    labels = {}
    pins = list(cell.shapes(port_idx).each())
    for shape in cell.shapes(text_idx).each():
        if shape.is_text():
            pos = shape.text.trans.disp
            labels[shape.text.string] = any(pin.bbox().contains(pos) for pin in pins)
    assert set(labels) == expected_ports[cell.name] and all(labels.values()), (cell.name, labels)
    all_cells[cell.name] = {
        'instancias': children,
        'bbox_um': str(cell.dbbox()),
        'puertos_M2_69_16': labels,
        'capas_directas': {
            str(layout.get_info(i)): cell.shapes(i).size() for i in layout.layer_indexes()
            if not cell.shapes(i).is_empty()
        },
    }
active = pya.Region(top.begin_shapes_rec(layout.find_layer(65,20)))
poly = pya.Region(top.begin_shapes_rec(layout.find_layer(66,20)))
gate_count = (active & poly).merged().count()
assert gate_count == transistors[top.name], gate_count

app = pya.Application.instance()
mw = app.main_window()
mw.load_layout(str(gds), '', 0)
view = mw.current_view()
view.load_layer_props(layer_props)
view.add_missing_layers()
view.max_hier()
view.zoom_fit()
image = report.with_suffix('.png')
view.save_image(str(image), 1720, 680)
assert image.is_file() and image.stat().st_size > 0
data = {
    'klayout': app.version(), 'gds': gds.name,
    'sha256': hashlib.sha256(gds.read_bytes()).hexdigest(),
    'top': top.name, 'dbu_um': layout.dbu, 'canales_MOS': gate_count,
    'celdas': all_cells, 'imagen': image.name,
}
report.write_text(json.dumps(data, indent=2, sort_keys=True) + '\n', encoding='utf-8')
print('KLAYOUT_PASS', top.name, data['sha256'], gate_count, len(all_cells))
