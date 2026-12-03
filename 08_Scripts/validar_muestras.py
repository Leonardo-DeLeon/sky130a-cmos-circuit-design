"""Pruebas de netlist, SPICE y consultas de portabilidad desde la raíz actual."""
import csv
import hashlib
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile

root=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(root/'06_Visor_Circuitos'))
from proyecto import read_catalog
from ejecucion import esquema_copia, ejecutar_banco, validar_banco

catalog=read_catalog()
activities={a['numero']:next(v for v in a['variantes'] if v['rol']=='definitiva') for a in catalog['actividades']}
env=dict(os.environ,PDK_ROOT=os.environ.get('PDK_ROOT','/usr/local/share/pdk'),PDK='sky130A',PYTHONNOUSERSITE='1')
for key in ('XSCHEM_USER_LIBRARY_PATH','PYTHONPATH','PYTHONHOME','DISPLAY'):
    env.pop(key,None)
target=Path(sys.argv[1]).resolve()
target.mkdir(parents=True,exist_ok=True)
def group(v,k):
    return [Path(i['ruta']) for i in v['archivos'][k]]
with (target/'BANCOS_PORTABLE.csv').open('w',newline='') as f:
    w=csv.writer(f)
    w.writerow(('actividad','fase','banco','resolucion'))
    for n,v in [(a['numero'],v) for a in catalog['actividades'] for v in a['variantes']]+[(v.get('actividad_relacionada','didáctica'),v) for v in catalog['accesos_previos']]:
        for phase in ('pre','post'):
            for path in [Path(i['ruta']) for i in v['archivos'].get('bancos_'+phase,[])]:
                try:
                    validar_banco(path,env)
                except (ValueError,OSError) as exc:
                    w.writerow((n,phase,path.relative_to(root),str(exc)))
                else:
                    w.writerow((n,phase,path.relative_to(root),'OK'))

def call(cmd,cwd,log,env=env):
    print(repr(cmd),flush=True)
    with log.open('w') as f:
        proc=subprocess.run(cmd,cwd=cwd,env=env,stdout=f,stderr=subprocess.STDOUT)
        print(f'exit={proc.returncode}',flush=True)
    proc.check_returncode()
    return log.read_text(errors='replace')

if '--solo-bancos' in sys.argv:
    sys.exit(0)

for num, cell in ((3,'NOR2_COMPACT'),(18,'DFF_MS')):
    v=activities[num]
    root_run=Path(tempfile.mkdtemp(prefix=f'Act{num}_',dir=target))
    for kind in ('esquema','banco'):
        source=group(v,kind)[0]
        work=root_run/kind
        work.mkdir()
        copied,xenv=esquema_copia(source,work,env)
        flag=int(kind=='esquema')
        log=call([env.get('SKY130_XSCHEM','xschem'),'-x','-n','-s','-q','--rcfile',
                  str(root/'07_Entorno/xschemrc'),'--tcl',f'set top_is_subckt {flag}',
                  '-o',str(work),str(copied)],work,root_run/(kind+'.log'),xenv)
        text=(work/(copied.stem+'.spice')).read_text()
        assert not re.search(r'IS MISSING|symbol not found|\*\*.*\bMISSING\b',text+log,re.I)
        assert cell.lower() in text.lower()
        print(f'{num} {kind} DUT {cell}; SHA256 {hashlib.sha256(text.encode()).hexdigest()}',flush=True)
    for phase, file in (('pre','PRE_tt_27.spice'),('post','POST_tt_27.spice')) if num==3 else (('pre','TB.spice'),('post','TB.spice')):
        path=next(p for p in group(v,'bancos_'+phase) if p.name==file)
        run=ejecutar_banco(path,root_run,env.get('SKY130_NGSPICE','ngspice'),env)
        print(f'{num} {phase} Ngspice OK; salidas '+', '.join(p.name for p in run.iterdir() if p.is_file()),flush=True)
        references=list(path.parent.glob('*.tsv'))+list(path.parent.glob('*.raw'))
        for produced in sorted(p for p in run.iterdir() if p.suffix in ('.tsv','.raw','.csv','.txt')):
            ref=next((p for p in references if p.name==produced.name),None)
            if ref and ref.suffix=='.tsv':
                print(f'{produced.name} identidad de datos {produced.read_bytes()==ref.read_bytes()}',flush=True)
    design=group(v,'layout')[0]
    work=root_run/'magic'
    work.mkdir()
    for mag in design.parent.glob('*.mag'):
        shutil.copy2(mag,work)
    tcl=work/'leer.tcl'
    tcl.write_text(f'load {design.stem} -dereference -fail\n'
                   'puts "CELDAS [cellname list allcells]"\n'
                   'drc style drc(full)\nselect top cell\nbox [select bbox]\n'
                   'drc check\ndrc catchup\nputs "DRC_COUNT [drc list count total]"\nquit -noprompt\n')
    log=call([env.get('SKY130_MAGIC','magic'),'-dnull','-noconsole','-rcfile',
              str(Path(env['PDK_ROOT'])/env['PDK']/'libs.tech/magic/sky130A.magicrc'),str(tcl)],
              work,root_run/'magic.log')
    assert 'DRC_COUNT 0' in log and 'CELDAS' in log and cell in log
    print(f'{num} Magic DRC_COUNT 0',flush=True)
