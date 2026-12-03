"""Inspección y captura de GDSII con la API nativa de KLayout."""
import hashlib
import json
import os
from pathlib import Path
import sys

import klayout.db as db
import klayout.lay as lay

gds = Path(sys.argv[1]).resolve(strict=True)
layout = db.Layout()
layout.read(str(gds))
top, = layout.top_cells()
assert layout.cells() == 1 and top.name == gds.stem == "CURRENT_SOURCE"

layers = {}
labels = {}
geometry = {}
for i in layout.layer_indices():
    name = str(layout.get_info(i))
    shapes = [s.to_s() for s in top.shapes(i).each()]
    if not shapes:
        continue
    layers[name] = len(shapes)
    geometry[name] = sorted(shapes)
    for s in top.shapes(i).each():
        if s.is_text():
            assert s.text.string not in labels
            labels[s.text.string] = dict(capa=name, x_um=s.text.x*layout.dbu, y_um=s.text.y*layout.dbu)
assert set(labels) == {"GND", "VDD", "VOUT", "VBIAS"}
assert all(label["capa"] == "68/5" for label in labels.values())
assert layers["68/16"] == 4 and "64/20" in layers

active = db.Region(top.shapes(layout.layer(65, 20)))
nwell = db.Region(top.shapes(layout.layer(64, 20)))
poly = db.Region(top.shapes(layout.layer(66, 20)))
taps = db.Region(top.shapes(layout.layer(65, 44)))
gates = sorted((round(p.bbox().height()*layout.dbu, 6), round(p.bbox().width()*layout.dbu, 6))
               for p in (active & poly).each())
assert gates == [(8., 2.)] and taps.merged().count() == 2
assert (active - nwell).is_empty()
assert (taps & nwell).merged().count() == (taps - nwell).merged().count() == 1
view = lay.LayoutView()
view.load_layout(str(gds))
lyp = Path(os.environ["PDK_ROOT"])/os.environ["PDK"]/"libs.tech/klayout/tech/sky130A.lyp"
view.load_layer_props(str(lyp), -1, True)
view.max_hier()
view.zoom_fit()
png = gds.with_name(gds.stem + "_klayout.png")
view.save_image(str(png), 720, 1050)
assert png.stat().st_size > 100
report = {"klayout": db.__version__, "top": top.name, "celdas": layout.cells(),
          "dbu_um": layout.dbu, "bbox_um": str(top.bbox().to_dtype(layout.dbu)), "capas": layers,
          "puertos": labels, "canales_W_L_um": gates, "taps": taps.merged().count(),
          "sha256_gds": hashlib.sha256(gds.read_bytes()).hexdigest(),
          "sha256_geometria": hashlib.sha256(json.dumps(geometry, sort_keys=True).encode()).hexdigest()}
gds.with_name("klayout.json").write_text(json.dumps(report, indent=2) + "\n")
print(json.dumps(report, indent=2))
print(f"KLAYOUT_OK {top.name}")
