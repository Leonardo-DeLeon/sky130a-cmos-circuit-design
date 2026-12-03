"""Inspecciona geometría, jerarquía, capas y puertos usando KLayout."""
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
assert top.name == gds.stem == "RING5" and layout.cells() == 2
child = layout.cell("INV")
instances = sorted((inst.cell.name, inst.trans.disp.x, inst.trans.disp.y) for inst in top.each_inst())
assert instances == [("INV", round(i * 1.7 / layout.dbu), 0) for i in range(8)]

hierarchy, geometry, labels = {}, {}, {}
for cell in (top, child):
    counts = {}
    geometry[cell.name] = {}
    labels[cell.name] = {}
    for i in layout.layer_indices():
        shapes = list(cell.shapes(i).each())
        if not shapes:
            continue
        layer = str(layout.get_info(i))
        counts[layer] = len(shapes)
        geometry[cell.name][layer] = sorted(shape.to_s() for shape in shapes)
        for shape in (s for s in shapes if s.is_text()):
            p = shape.text
            assert p.string not in labels[cell.name]
            labels[cell.name][p.string] = dict(capa=layer,x_um=p.x*layout.dbu,y_um=p.y*layout.dbu)
    hierarchy[cell.name] = counts

def region(layer, datatype):
    return db.Region(top.begin_shapes_rec(layout.layer(layer,datatype)))

ports = {"VDD","GND","OUT"}
internal = {"N1","N2","N3","N4","N5"}
assert set(labels["RING5"]) == ports | internal and set(labels["INV"]) == {"input","out","VDD","GND"}
assert {labels["RING5"][p]["capa"] for p in ports} == {"68/5"}
assert {labels["RING5"][p]["capa"] for p in internal} == {"69/5"}
assert hierarchy["RING5"]["68/16"] == 3
channels = region(65,20)&region(66,20)
well = region(64,20)
taps = region(65,44)
widths = {}
for name, gates in (("pmos",channels&well),("nmos",channels-well)):
    wl = [(round(r.bbox().height()*layout.dbu,6),round(r.bbox().width()*layout.dbu,6)) for r in gates.each()]
    assert Counter(wl) == {(0.42,0.15):8}
    widths[name] = sorted(wl)
n_taps, p_taps = (taps&well).merged().count(), (taps-well).merged().count()
assert (n_taps,p_taps) == (8,8)
digest = hashlib.sha256(json.dumps([geometry,instances],sort_keys=True).encode()).hexdigest()

tech = Path(os.environ["PDK_ROOT"],os.environ["PDK"],"libs.tech/klayout/tech/sky130A.lyp")
view = lay.LayoutView()
view.load_layout(str(gds))
view.load_layer_props(str(tech), -1, True)
view.max_hier()
view.zoom_fit()
png = gds.with_name("RING5_klayout.png")
view.save_image(str(png),1600,680)
assert png.stat().st_size > 1000
report = dict(version=db.__version__,top=top.name,celda_hija=child.name,instancias_x_y_dbu=instances,
              dbu_um=layout.dbu,bbox_um=str(top.bbox().to_dtype(layout.dbu)),capas=hierarchy,
              puertos={k:labels["RING5"][k] for k in sorted(ports)},
              etiquetas_internas={k:labels["RING5"][k] for k in sorted(internal)},
              pines_celda_hija=labels["INV"],canales_W_L_um=widths,taps_n=n_taps,taps_p=p_taps,
              sha256_gds=hashlib.sha256(gds.read_bytes()).hexdigest(),sha256_geometria=digest)
gds.with_name("klayout.json").write_text(json.dumps(report,indent=2)+"\n")
print(json.dumps(report,indent=2))
print("KLAYOUT_OK RING5")
