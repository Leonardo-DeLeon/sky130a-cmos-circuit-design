"""Abrir con klayout_app.exe -t -rm ver_25d.py para conservar la ventana."""
import pya, traceback
from pathlib import Path
root=Path(__file__).resolve().parent.parent
try:
    app=pya.Application.instance()
    mw=app.main_window()
    cv=mw.load_layout(str(root/'espejo_corriente.gds'),0)
    view=mw.current_view()
    view.load_layer_props(str(root/'tecnologia/sky130A.lyp'))
    view.add_missing_layers()
    view.max_hier()
    view.zoom_fit()
    macro=pya.Macro(str(root/'tecnologia/sky130.lyd25'))
    result=macro.run()
    (root/'logs/abrir_25d.log').write_text(f'KLayout {app.version()}\nGDS: {cv.filename()}\nMacro: sky130.lyd25\nResultado: {result}\n',encoding='utf-8')
except Exception:
    (root/'logs/abrir_25d.log').write_text(traceback.format_exc(),encoding='utf-8')
    raise
