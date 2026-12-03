"""Inspect the actual delivered GDSII with KLayout in viewer mode."""
from collections import Counter
import hashlib
import json
from pathlib import Path

import pya

expected = {
    'RCA4': ((70,), set('A0 A1 A2 A3 B0 B1 B2 B3 Cin S0 S1 S2 S3 Cout VDD GND'.split()),
             {'FULL_ADDER':4}, 168),
    'FULL_ADDER': ((70,), set('A B Cin S Cout VDD GND'.split()), {'HALF_ADDER':2,'OR2':1}, 42),
    'HALF_ADDER': ((70,), set('A B S C VDD GND'.split()), {'XOR2_CMOS':1,'AND2_COMPACT':1}, 18),
    'XOR2_CMOS': ((69,), set('A B Y VDD GND'.split()), {}, 12),
    'AND2_COMPACT': ((69,70), set('A B Z VDD GND'.split()), {}, 6),
    'OR2': ((67,68,69,70), set('A B Y VDD GND'.split()), {}, 6),
}


def open_gds(path):
    layout = pya.Layout()
    layout.read(str(path))
    return layout


def layer_map(layout):
    return {(info.layer,info.datatype):i
            for i in layout.layer_indexes() for info in [layout.get_info(i)]}


def instances(layout,cell):
    return sorted((layout.cell(i.cell_index).name,str(i.trans)) for i in cell.each_inst())


def compare_subcells(layout, ref):
    table, ref_table = layer_map(layout), layer_map(ref)
    assert layout.dbu == ref.dbu
    diffs = {}
    for reference in ref.each_cell():
        candidate = layout.cell(reference.name)
        assert instances(layout,candidate) == instances(ref,reference)
        checked = []
        for key in sorted(ref_table):
            before = reference.shapes(ref_table[key])
            if before.is_empty():
                continue
            after = candidate.shapes(table[key])
            assert (pya.Region(before) ^ pya.Region(after)).is_empty(), (reference.name,key)
            texts = lambda shapes: sorted(str(x.text) for x in shapes.each() if x.is_text())
            assert texts(before) == texts(after), (reference.name,key)
            checked.append('/'.join(map(str,key)))
        for key,i in table.items():
            if key not in ref_table or reference.shapes(ref_table[key]).is_empty():
                assert candidate.shapes(i).is_empty(), (reference.name,key)
        diffs[reference.name] = checked
    return diffs


gds = Path(gds_path)
output = Path(report_path)
layout = open_gds(gds)
reference = open_gds(reference_path)
assert [c.name for c in layout.top_cells()] == ['RCA4']
assert {c.name for c in layout.each_cell()} == set(expected)
top = layout.top_cell()
all_layers = layer_map(layout)
assert {(64,20),(65,20),(65,44),(66,20),(67,20),(67,44),(68,20),(68,44),
        (69,20),(69,44),(70,20),(70,44),(71,20)} <= set(all_layers)
details = {}
for cell in layout.each_cell():
    port_layers, ports, children, channels = expected[cell.name]
    sizes = Counter(name for name,_ in instances(layout,cell))
    assert sizes == children, (cell.name,sizes)
    terminals = {}
    for layer in port_layers:
        ti, pi = all_layers.get((layer,5)), all_layers.get((layer,16))
        if ti is None and pi is None:
            continue
        assert ti is not None and pi is not None
        pins = list(cell.shapes(pi).each())
        texts = [s.text for s in cell.shapes(ti).each() if s.is_text()]
        assert len(pins) == len(texts), (cell.name,layer,len(pins),len(texts))
        for t in texts:
            assert t.string not in terminals and any(p.bbox().contains(t.trans.disp) for p in pins)
            terminals[t.string] = layer
    assert set(terminals) == ports, (cell.name,terminals)
    region = lambda l,d: pya.Region(cell.begin_shapes_rec(all_layers[(l,d)]))
    gate = (region(65,20) & region(66,20)).merged().count()
    well,tap = region(64,20),region(65,44)
    n_taps = (well & tap).merged().count()
    p_taps = (tap - well).merged().count()
    assert gate == channels and n_taps and p_taps, (cell.name,gate,n_taps,p_taps)
    details[cell.name] = dict(bbox_um=str(cell.dbbox()),instancias=sizes,
                              transformaciones=instances(layout,cell),capa_por_puerto=terminals,
                              canales_MOS=gate,taps_en_nwell=n_taps,taps_fuera_nwell=p_taps,
                              capas={'/'.join(map(str,key)):cell.shapes(i).size()
                                     for key,i in all_layers.items() if not cell.shapes(i).is_empty()})
assert details['RCA4']['taps_en_nwell'] == 4 * details['FULL_ADDER']['taps_en_nwell']
assert details['RCA4']['taps_fuera_nwell'] == 4 * details['FULL_ADDER']['taps_fuera_nwell']
assert not any(details['RCA4']['capas'].get(layer) for layer in ('64/20','65/20','66/20'))
cells_checked = compare_subcells(layout,reference)

app = pya.Application.instance()
main = app.main_window()
main.load_layout(str(gds),'',0)
view = main.current_view()
view.load_layer_props(layer_props)
view.add_missing_layers()
view.max_hier()
view.zoom_fit()
png = output.with_suffix('.png')
view.save_image(str(png),2000,580)
assert png.is_file() and png.stat().st_size > 0
report = dict(top=top.name,klayout=app.version(),dbu_um=layout.dbu,
              sha256=hashlib.sha256(gds.read_bytes()).hexdigest(),celdas=details,
              subceldas_identicas_al_GDS_FA=cells_checked,imagen=png.name)
output.write_text(json.dumps(report,indent=2,sort_keys=True)+'\n',encoding='utf-8')
print('KLAYOUT_PASS',top.name,168,16,report['sha256'])
