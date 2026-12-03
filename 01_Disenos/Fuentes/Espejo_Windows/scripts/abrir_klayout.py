import pya, json
from pathlib import Path
root=Path(__file__).resolve().parent.parent
tech=pya.Technology.create_technology('sky130_espejo')
tech.load(str(root/'tecnologia/sky130A.lyt'))
tech.base_path=str(root/'tecnologia')
mw=pya.Application.instance().main_window()
cv=mw.load_layout(str(root/'espejo_corriente.gds'),tech.name,0)
view=mw.current_view()
view.load_layer_props(str(root/'tecnologia/sky130A.lyp'))
view.add_missing_layers()
view.max_hier()
view.zoom_fit()
layout=cv.layout()
top=layout.top_cell()
layers=[]
for index in layout.layer_indexes():
    info=layout.get_info(index)
    layers.append(dict(layer=info.layer,datatype=info.datatype,shapes=top.shapes(index).size()))
channel=pya.Region(top.begin_shapes_rec(layout.layer(65,20))) & pya.Region(top.begin_shapes_rec(layout.layer(66,20)))
channels=[str(poly.bbox()) for poly in channel.each()]
data=dict(version=pya.Application.instance().version(),top=top.name,dbu_um=layout.dbu,bbox_um=str(top.dbbox()),layers=layers,channel_count=len(channels),channels_dbu=channels,technology=tech.name)
assert data['channel_count']==2, data
assert {(65,20),(66,20),(67,20),(67,44),(68,20)} <= {(l['layer'],l['datatype']) for l in layers}
(root/'resultados/klayout.json').write_text(json.dumps(data,indent=2))
view.save_image(str(root/'resultados/layout_klayout.png'),1600,1000)
