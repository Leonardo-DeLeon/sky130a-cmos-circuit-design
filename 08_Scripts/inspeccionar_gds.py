"""Inspección GDSII con KLayout, disponible sin sesión gráfica."""
import hashlib
import json
from pathlib import Path
import sys
import klayout.db as db
import klayout.lay as lay

source, outfile = map(Path,sys.argv[1:])
layout=db.Layout()
layout.read(str(source))
cells={}
for cell in layout.each_cell():
    cells[cell.name]={
        'bbox_µm':str(cell.dbbox()),
        'instancias':[{'celda':i.cell.name,'transformacion':str(i.cplx_trans)} for i in cell.each_inst()],
        'capas':{str(layout.get_info(layer)):cell.shapes(layer).size()
                 for layer in layout.layer_indexes() if not cell.shapes(layer).is_empty()},
    }
tops=[c.name for c in layout.top_cells()]
assert len(tops)==1 and cells[tops[0]]['capas']
result={'api':db.__version__,'sha256':hashlib.sha256(source.read_bytes()).hexdigest(),
        'archivo':source.name,'top':tops[0],'dbu_um':layout.dbu,'celdas':cells}
outfile.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
view=lay.LayoutView()
view.load_layout(str(source))
view.max_hier()
view.zoom_fit()
view.save_image(str(outfile.with_suffix('.png')),1200,800)
print('KLAYOUT_OK',tops[0])
