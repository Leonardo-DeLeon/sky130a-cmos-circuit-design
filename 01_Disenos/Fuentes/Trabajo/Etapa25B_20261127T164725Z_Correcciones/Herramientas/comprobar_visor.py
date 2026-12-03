"""Prueba el menú real con WSLg y exporta evidencia del banco abierto."""
from pathlib import Path
import io
import json
import os
import re
import runpy
import subprocess
import sys
import xml.etree.ElementTree as ET

UNIT = Path(__file__).resolve().parents[1]
ROOT = UNIT.parents[2]
VISOR = ROOT/'06_Visor_Circuitos'
sys.path.insert(0,str(VISOR))
module = runpy.run_path(str(VISOR/'circuitos'),run_name='visor_25b')
implementation = module['open_xschem'].__globals__
original_run = implementation['run']
destination = UNIT/'Integracion'
current = None


def run(command, **kwargs):
    if Path(command[0]).name != 'xschem':
        return original_run(command, **kwargs)
    args = list(command)
    name = Path(args[-1]).name
    assert name == current.name, (name,current)
    wd = Path(kwargs['cwd'])
    assert wd != current.parent
    assert (wd/name).read_bytes()==current.read_bytes()
    assert 'Usa la opción 15' in args[args.index('--tcl')+1]
    stem = current.stem
    svg = destination/f'{stem}.svg'
    mark = destination/f'{stem}_WSLg.txt'
    env = kwargs['env']
    env.update(SKY25B_VISTA=str(svg), SKY25B_MARCA=str(mark))
    args[args.index('--tcl')+1] += '''
after 800 {
    set f [open $env(SKY25B_MARCA) w]
    puts $f "visible=[winfo viewable .]"
    puts $f "display=[winfo screen .]"
    puts $f "esquema=[xschem get current_name]"
    close $f
    xschem zoom_full center
    xschem print svg $env(SKY25B_VISTA) 1400 900
    exit
}
'''
    result = original_run(args,timeout=18,**kwargs)
    check = mark.read_text()
    assert 'visible=1' in check and name in check
    tree=ET.parse(svg)
    assert len(list(tree.iter()))>30
    assert not list(wd.glob('*.raw')) and not list(wd.glob('*.spice'))
    print(check.strip(), f'bytes_svg={svg.stat().st_size}', sep='\n')
    return result


implementation['run'] = run
catalog = module['read_catalog']()
for activity in catalog['actividades']:
    number = activity['numero']
    if number not in (3,4,5,7,8,9,10,11):
        continue
    v = activity['variantes'][0]
    current = Path(v['archivos']['banco'][0]['ruta'])
    print(f'\nActividad {number} · opción 2 · {current}',flush=True)
    saved = sys.stdin
    sys.stdin = io.StringIO('2\n0\n')
    try:
        module['circuit_menu'](v,module['activity_title'](activity))
        assert (destination/f'{current.stem}_WSLg.txt').exists()
    finally:
        sys.stdin = saved
