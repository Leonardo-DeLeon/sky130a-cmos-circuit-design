"""KLayout inspection of the delivered Full Adder GDSII."""
from collections import Counter
import hashlib
import json
from pathlib import Path
import pya

expected = {
    'FULL_ADDER': ((70,), {'A','B','Cin','S','Cout','VDD','GND'}, {'HALF_ADDER':2,'OR2':1}, 42),
    'HALF_ADDER': ((70,), {'A','B','S','C','VDD','GND'}, {'XOR2_CMOS':1,'AND2_COMPACT':1}, 18),
    'XOR2_CMOS': ((69,), {'A','B','Y','VDD','GND'}, {}, 12),
    'AND2_COMPACT': ((69,70), {'A','B','Z','VDD','GND'}, {}, 6),
    'OR2': ((67,68,69,70), {'A','B','Y','VDD','GND'}, {}, 6),
}
gds=Path(gds_path)
output=Path(report_path)
layout=pya.Layout()
layout.read(str(gds))
assert [c.name for c in layout.top_cells()]==['FULL_ADDER']
top=layout.top_cell()
details={}
all_layers={i:layout.get_info(i) for i in layout.layer_indexes()}
used={(v.layer,v.datatype) for v in all_layers.values()}
assert {(64,20),(65,20),(65,44),(66,20),(67,20),(67,44),(68,20),(68,44),
        (69,20),(69,44),(70,20),(70,44),(71,20)}<=used
for cell in layout.each_cell():
    port_layers,ports,children,channels=expected[cell.name]
    sizes=Counter(layout.cell(i.cell_index).name for i in cell.each_inst())
    assert sizes==children,(cell.name,sizes)
    terminal_map={}
    for layer in port_layers:
        ti,pi=layout.find_layer(layer,5),layout.find_layer(layer,16)
        if ti is None and pi is None:
            continue
        assert ti is not None and pi is not None
        pins=list(cell.shapes(pi).each())
        texts=[s.text for s in cell.shapes(ti).each() if s.is_text()]
        assert len(pins)==len(texts),(cell.name,layer)
        for t in texts:
            assert t.string not in terminal_map and any(p.bbox().contains(t.trans.disp) for p in pins)
            terminal_map[t.string]=layer
    assert set(terminal_map)==ports,(cell.name,terminal_map)
    region=lambda l,d:pya.Region(cell.begin_shapes_rec(layout.find_layer(l,d)))
    gate=(region(65,20)&region(66,20)).merged().count()
    well,tap=region(64,20),region(65,44)
    n_taps=(well&tap).merged().count()
    p_taps=(tap-well).merged().count()
    assert gate==channels and n_taps and p_taps,(cell.name,gate,n_taps,p_taps)
    details[cell.name]=dict(bbox_um=str(cell.dbbox()),instancias=sizes,capa_por_puerto=terminal_map,
                            canales_MOS=gate,taps_en_nwell=n_taps,taps_fuera_nwell=p_taps,
                            capas={str(info):cell.shapes(i).size() for i,info in all_layers.items()
                                   if not cell.shapes(i).is_empty()})
app=pya.Application.instance()
main=app.main_window()
main.load_layout(str(gds),'',0)
view=main.current_view()
view.load_layer_props(layer_props)
view.add_missing_layers()
view.max_hier()
view.zoom_fit()
png=output.with_suffix('.png')
view.save_image(str(png),1840,680)
assert png.is_file() and png.stat().st_size>0
report=dict(top=top.name,klayout=app.version(),dbu_um=layout.dbu,
            sha256=hashlib.sha256(gds.read_bytes()).hexdigest(),celdas=details,imagen=png.name)
output.write_text(json.dumps(report,indent=2,sort_keys=True)+'\n',encoding='utf-8')
print('KLAYOUT_PASS',top.name,42,7,report['sha256'])
