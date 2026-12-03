"""Inspect the actual delivered GDSII with KLayout in viewer mode."""
from collections import Counter
import hashlib
import json
from pathlib import Path

import pya

expected = {
    'CMP4': ((70,), set('A3 A2 A1 A0 B3 B2 B1 B0 GT EQ LT VDD GND'.split()),
             {'CMP2':2,'AND2_COMPACT':3,'OR2':2}, 226),
    'CMP2': ((70,), set('A1 A0 B1 B0 GT EQ LT VDD GND'.split()),
             {'CMP1':2,'AND2_COMPACT':3,'OR2':2}, 98),
    'CMP1': ((70,), set('A B GT EQ LT VDD GND'.split()),
             {'INV':2,'AND2_COMPACT':2,'XNOR2':1}, 34),
    'XNOR2': ((67,69), set('A B Y VDD GND'.split()), {}, 18),
    'AND2_COMPACT': ((67,68), set('A B Z VDD GND'.split()), {}, 6),
    'OR2': ((67,68), set('A B Y VDD GND'.split()), {}, 6),
    'INV': ((67,68), set('input out VDD GND'.split()), {}, 2),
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


def compare_subcells(layout, reference):
    current, saved = layer_map(layout), layer_map(reference)
    assert layout.dbu == reference.dbu
    layers_checked={}
    for leaf in reference.each_cell():
        cell=layout.cell(leaf.name)
        assert instances(layout,cell)==instances(reference,leaf), leaf.name
        checked=[]
        for key in current.keys() | saved.keys():
            before=leaf.shapes(saved[key]) if key in saved else None
            after=cell.shapes(current[key]) if key in current else None
            if before is None or before.is_empty():
                assert after is None or after.is_empty(),(leaf.name,key)
                continue
            assert after is not None and not after.is_empty(),(leaf.name,key)
            assert (pya.Region(before)^pya.Region(after)).is_empty(),(leaf.name,key)
            texts=lambda shapes:sorted(str(x.text) for x in shapes.each() if x.is_text())
            assert texts(before)==texts(after),(leaf.name,key)
            checked.append('/'.join(map(str,key)))
        layers_checked[leaf.name]=sorted(checked)
    return layers_checked


gds = Path(gds_path)
output = Path(report_path)
layout = open_gds(gds)
assert [c.name for c in layout.top_cells()] == ['CMP4']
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
assert not any(details['CMP4']['capas'].get(layer) for layer in ('64/20','65/20','66/20'))

identical=compare_subcells(layout,open_gds(reference_path))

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
              subceldas_identicas_al_GDS_CMP2=identical,imagen=png.name)
output.write_text(json.dumps(report,indent=2,sort_keys=True)+'\n',encoding='utf-8')
print('KLAYOUT_PASS',top.name,226,13,report['sha256'])
