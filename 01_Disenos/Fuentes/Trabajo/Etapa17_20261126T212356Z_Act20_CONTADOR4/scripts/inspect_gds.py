"""Inspección jerárquica del GDSII con KLayout 0.30.12."""
from collections import Counter
from pathlib import Path
import hashlib
import json

try:
    import pya
except ImportError:
    import klayout.db as pya

EXPECTED = {
    "CONTADOR4": ({"CLK":70,"RST":72,"Q0":72,"Q1":72,"Q2":72,"Q3":71,"VDD":72,"GND":72},
                  {"JK_FF":4,"INV":1,"AND2_COMPACT":5,"OR2":3},394,104),
    "JK_FF": (dict.fromkeys(("J","K","CLK","Q","Qbar","VDD","GND"),70),
              {"DFF_MS":1,"INV":1,"AND2_COMPACT":2,"OR2":1},86,23),
    "OR2": ({"A":68,"B":68,"Y":67,"VDD":68,"GND":68},{},6,2),
    "DFF_MS": (dict.fromkeys(("D","CLK","Q","Qbar","VDD","GND"),70),
               {"INV":6,"NOR2_COMPACT":1,"AND2_COMPACT":1,"LATCH_D":2},66,18),
    "LATCH_D": (dict.fromkeys(("D","EN","Q","Qbar","VDD","GND"),70),
                {"INV":1,"AND2_COMPACT":2,"LATCH_SR":1},22,5),
    "LATCH_SR": ({"S":68,"R":68,"Q":70,"Qbar":70,"VDD":69,"GND":69},
                 {"NOR2_COMPACT":2},8,2),
    "NOR2_COMPACT": ({"A":68,"B":68,"Z":67,"VDD":67,"GND":68},{},4,1),
    "AND2_COMPACT": ({"A":68,"B":68,"Z":67,"VDD":68,"GND":68},{},6,1),
    "INV": ({"input":68,"out":67,"VDD":67,"GND":67},{},2,1),
}


def read(path):
    layout = pya.Layout()
    layout.read(str(path))
    return layout


def layer_map(layout):
    return {(info.layer,info.datatype):i for i in layout.layer_indexes()
            for info in [layout.get_info(i)]}


def instance_list(layout,cell):
    return sorted((layout.cell(i.cell_index).name,str(i.trans)) for i in cell.each_inst())


def compare_geometry(layout, reference):
    assert layout.dbu == reference.dbu
    actual, original = layer_map(layout), layer_map(reference)
    checked = {}
    for old in reference.each_cell():
        new = layout.cell(old.name)
        assert instance_list(layout,new) == instance_list(reference,old)
        checked[old.name] = []
        for layer in sorted(actual.keys() | original.keys()):
            a = pya.Region(new.shapes(actual[layer])) if layer in actual else pya.Region()
            b = pya.Region(old.shapes(original[layer])) if layer in original else pya.Region()
            assert (a ^ b).is_empty(), (old.name,layer)
            if not a.is_empty():
                checked[old.name].append(f"{layer[0]}/{layer[1]}")
    return checked


def inspect(layout):
    assert [c.name for c in layout.top_cells()] == ["CONTADOR4"]
    assert {c.name for c in layout.each_cell()} == set(EXPECTED)
    layers = layer_map(layout)
    assert {(64,20),(65,20),(65,44),(66,20),(67,20),(67,44),(68,20),(68,44),
            (69,20),(69,44),(70,20),(70,44),(71,20),(71,44),(72,20)} <= set(layers)
    inventory = {}
    for cell in layout.each_cell():
        want_ports, children, want_mos, want_taps = EXPECTED[cell.name]
        instances = instance_list(layout,cell)
        assert Counter(name for name,_ in instances) == children
        terminals = {}
        for layer in set(want_ports.values()):
            pins=[s.bbox() for s in cell.shapes(layers[layer,16]).each()]
            texts=[s.text for s in cell.shapes(layers[layer,5]).each()
                   if s.is_text() and any(pin.contains(s.text.trans.disp) for pin in pins)]
            assert len(texts)==len(pins),(cell.name,layer,texts,pins)
            for t in texts:
                assert t.string not in terminals and any(p.contains(t.trans.disp) for p in pins)
                terminals[t.string]=layer
        assert terminals==want_ports,(cell.name,terminals,want_ports)

        def region(layer,dtype):
            return pya.Region(cell.begin_shapes_rec(layers[layer,dtype]))

        mos = (region(65,20) & region(66,20)).merged().count()
        well,tap = region(64,20),region(65,44)
        taps = [(tap & well).merged().count(),(tap-well).merged().count()]
        assert mos==want_mos and taps==[want_taps,want_taps], (cell.name,mos,taps)
        inventory[cell.name] = dict(
            bbox_um=str(cell.dbbox()),width_um=cell.dbbox().width(),height_um=cell.dbbox().height(),
            ports=terminals,channels_mos=mos,taps_nwell=taps[0],taps_substrate=taps[1],
            instances=instances,
            layers={f"{layer}/{dtype}":cell.shapes(i).size()
                    for (layer,dtype),i in layers.items() if not cell.shapes(i).is_empty()},
        )
    return inventory


def generate(gds, output, reference, layer_props=None):
    layout = read(gds)
    inventory = inspect(layout)
    identical = compare_geometry(layout,read(reference))
    image = None
    if layer_props is not None:
        app = pya.Application.instance()
        version = app.version()
        main = app.main_window()
        main.load_layout(str(gds),"",0)
        view = main.current_view()
        view.load_layer_props(layer_props)
        view.add_missing_layers()
        view.max_hier()
        view.zoom_fit()
        png = output.with_suffix(".png")
        view.save_image(str(png),1550,1450)
        assert png.is_file() and png.stat().st_size > 0
        image = png.name
    else:
        version = pya.__version__
    digest = hashlib.sha256(gds.read_bytes()).hexdigest()
    report = dict(top="CONTADOR4",version=version,dbu_um=layout.dbu,sha256=digest,
                  cells=inventory,identical_geometry_layers=identical,image=image)
    output.write_text(json.dumps(report,indent=2,sort_keys=True)+"\n",encoding="utf-8")
    print("KLAYOUT_PASS CONTADOR4 394 8",digest)


if "gds_path" in globals():
    generate(Path(gds_path),Path(report_path),Path(jk_path),layer_props)
elif __name__ == "__main__":
    import sys
    generate(*map(Path,sys.argv[1:]))
