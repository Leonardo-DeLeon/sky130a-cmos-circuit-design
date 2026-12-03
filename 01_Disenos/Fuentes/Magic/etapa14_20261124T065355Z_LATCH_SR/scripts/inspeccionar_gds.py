"""Inspecciona el GDSII entregado con KLayout en modo visor."""
from collections import Counter
from pathlib import Path
import hashlib
import json

import pya

EXPECTED_PORTS = {
    "LATCH_SR": {"S": 68, "R": 68, "Q": 70, "Qbar": 70, "VDD": 69, "GND": 69},
    "NOR2_COMPACT": {"A": 68, "B": 68, "Z": 67, "VDD": 67, "GND": 68},
}


def load(path):
    layout = pya.Layout()
    layout.read(str(path))
    return layout


def layer_map(layout):
    return {(layer.layer, layer.datatype): i for i in layout.layer_indexes()
            for layer in [layout.get_info(i)]}


def instances(layout, cell):
    return sorted((layout.cell(i.cell_index).name, str(i.trans)) for i in cell.each_inst())


def ports(cell, layers, expected):
    terminals = {}
    for layer in set(expected.values()):
        labels = [shape.text for shape in cell.shapes(layers[layer, 5]).each()
                  if shape.is_text()]
        pins = [shape.bbox() for shape in cell.shapes(layers[layer, 16]).each()]
        assert len(labels) == len(pins), (cell.name, layer, len(labels), len(pins))
        for label in labels:
            assert label.string not in terminals
            assert any(pin.contains(label.trans.disp) for pin in pins)
            terminals[label.string] = layer
    assert terminals == expected, (cell.name, terminals)
    return terminals


def inventory(layout, cell, layers):
    region = lambda layer, datatype: pya.Region(cell.begin_shapes_rec(layers[layer, datatype]))
    active, poly = region(65, 20), region(66, 20)
    well, tap = region(64, 20), region(65, 44)
    return {
        "bbox_um": str(cell.dbbox()),
        "instancias": instances(layout, cell),
        "canales_MOS": (active & poly).merged().count(),
        "taps_en_nwell": (well & tap).merged().count(),
        "taps_fuera_nwell": (tap - well).merged().count(),
        "capa_por_puerto": ports(cell, layers, EXPECTED_PORTS[cell.name]),
        "capas": {f"{layer}/{dtype}": cell.shapes(index).size()
                  for (layer, dtype), index in layers.items() if not cell.shapes(index).is_empty()},
    }


def compare_geometry(layout, reference):
    assert layout.dbu == reference.dbu
    actual_cell = layout.cell("NOR2_COMPACT")
    original_cell = reference.top_cell()
    assert original_cell.name == "NOR2_COMPACT"
    actual, original = layer_map(layout), layer_map(reference)
    checked = []
    for layer in sorted(actual.keys() | original.keys()):
        here = pya.Region(actual_cell.shapes(actual[layer])) if layer in actual else pya.Region()
        before = pya.Region(original_cell.shapes(original[layer])) if layer in original else pya.Region()
        assert (here ^ before).is_empty(), ("diferencia geometrica en NOR2", layer)
        if not here.is_empty():
            checked.append(f"{layer[0]}/{layer[1]}")
    return checked


gds = Path(gds_path)
output = Path(report_path)
layout = load(gds)
assert [cell.name for cell in layout.top_cells()] == ["LATCH_SR"]
assert {cell.name for cell in layout.each_cell()} == set(EXPECTED_PORTS)
layers = layer_map(layout)
assert {(64, 20), (65, 20), (65, 44), (66, 20), (67, 20), (67, 44), (68, 20),
        (68, 44), (69, 20), (69, 44), (70, 20)} <= set(layers)
details = {cell.name: inventory(layout, cell, layers) for cell in layout.each_cell()}
top, leaf = details["LATCH_SR"], details["NOR2_COMPACT"]
assert Counter(name for name, _ in top["instancias"]) == {"NOR2_COMPACT": 2}
assert not leaf["instancias"]
assert top["canales_MOS"] == 8 and leaf["canales_MOS"] == 4
assert (top["taps_en_nwell"], top["taps_fuera_nwell"]) == (2, 2)
assert (leaf["taps_en_nwell"], leaf["taps_fuera_nwell"]) == (1, 1)
assert not {"64/20", "65/20", "66/20"} & top["capas"].keys()
identical = compare_geometry(layout, load(reference_path))

app = pya.Application.instance()
main = app.main_window()
main.load_layout(str(gds), "", 0)
view = main.current_view()
view.load_layer_props(layer_props)
view.add_missing_layers()
view.max_hier()
view.zoom_fit()
png = output.with_suffix(".png")
view.save_image(str(png), 1500, 900)
assert png.is_file() and png.stat().st_size > 0
report = dict(top="LATCH_SR", klayout=app.version(), dbu_um=layout.dbu,
              sha256=hashlib.sha256(gds.read_bytes()).hexdigest(),
              sha256_NOR2_referencia=hashlib.sha256(Path(reference_path).read_bytes()).hexdigest(),
              celdas=details, capas_geometricas_NOR2_iguales=identical, imagen=png.name)
output.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8")
print("KLAYOUT_PASS LATCH_SR 8 6", report["sha256"])
