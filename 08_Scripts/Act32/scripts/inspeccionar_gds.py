"""Inspección física y exportación con la API nativa de KLayout."""
from collections import Counter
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
assert layout.cells() == 1 and top.name == gds.stem == "OPAMP_2STAGE"
pins = {"VINP", "VINN", "VOUT", "VDD", "GND", "IREF"}
internal = {"NX", "N1", "TAIL"}
layers = {}
labels = {}
geometry = {}
for i in layout.layer_indices():
    name = str(layout.get_info(i))
    shapes = list(top.shapes(i).each())
    if not shapes:
        continue
    layers[name] = len(shapes)
    geometry[name] = sorted(s.to_s() for s in shapes)
    for shape in (s for s in shapes if s.is_text()):
        t = shape.text
        assert t.string not in labels
        labels[t.string] = dict(capa=name,x_um=t.x*layout.dbu,y_um=t.y*layout.dbu)
assert set(labels) == pins | internal and all(v["capa"] == "69/5" for v in labels.values())
assert layers["69/16"] == len(pins)


def region(layer, datatype):
    return db.Region(top.shapes(layout.layer(layer,datatype)))


channels = region(65,20)&region(66,20)
well = region(64,20)
taps = region(65,44)
dimensions = {}
for name, gates in [("pmos", channels&well), ("nmos", channels-well)]:
    wl = sorted((round(p.bbox().height()*layout.dbu,6),round(p.bbox().width()*layout.dbu,6))
                for p in gates.each())
    dimensions[name] = wl
assert Counter(dimensions["nmos"]) == {(2.,1.):4,(2.,2.):1,(4.,2.):1,(12.,2.):1}
assert Counter(dimensions["pmos"]) == {(3.,1.):4,(36.,1.):1}
assert (taps&well).merged().count()==5 and (taps-well).merged().count()==7
cap, = region(89,44).each()
assert cap.bbox().width()*layout.dbu == cap.bbox().height()*layout.dbu == 22.
view = lay.LayoutView()
view.load_layout(str(gds))
lyp = Path(os.environ["PDK_ROOT"])/os.environ["PDK"]/"libs.tech/klayout/tech/sky130A.lyp"
view.load_layer_props(str(lyp), -1, True)
view.max_hier()
view.zoom_fit()
png = gds.with_name(gds.stem+"_klayout.png")
view.save_image(str(png), 1400, 840)
assert png.stat().st_size > 100
report = dict(klayout=db.__version__,top=top.name,celdas=layout.cells(),dbu_um=layout.dbu,
              bbox_um=str(top.bbox().to_dtype(layout.dbu)),capas=layers,
              puertos={k:labels[k] for k in sorted(pins)},
              etiquetas_internas={k:labels[k] for k in sorted(internal)},
              canales_W_L_um=dimensions,taps_n=5,taps_p=7,mim_W_L_um=[22.,22.],
              sha256_gds=hashlib.sha256(gds.read_bytes()).hexdigest(),
              sha256_geometria=hashlib.sha256(json.dumps(geometry,sort_keys=True).encode()).hexdigest())
gds.with_name("klayout.json").write_text(json.dumps(report,indent=2)+"\n")
print(json.dumps(report,indent=2))
print(f"KLAYOUT_OK {top.name}")
