"""Prepare and apply narrowly scoped references for Etapa 25A."""
import csv
import json
import os
from pathlib import Path
import re
import sys

from adquirir import ROOT, UNIT, sha, table

REG = UNIT/'Registros'
CAT = ROOT/'06_Visor_Circuitos/catalogo.json'
GENERATOR = ROOT/'06_Visor_Circuitos/vistas.py'
STATE = (ROOT/'04_Documentacion/ESTADO_PROYECTO.md').resolve()
OLD = Path(json.loads((UNIT/'Espejo/procedencia.json').read_text())['copia_activa'])
NEW = UNIT/'Espejo/Espejo_Corriente_NMOS_1a1_historico'
BACKUP = {row['original']:row for row in csv.DictReader((REG/'RESPALDO_SHA256.csv').open())}
LINKS = {
    ROOT/'01_Disenos/Circuitos_analogicos_CMOS/30/Revision_01': (OLD,NEW),
    ROOT/'02_Simulaciones/30/Resultados_01': (OLD/'resultados',NEW/'resultados'),
}
REPORTS = {3:'INFORME_NOR2_PRE_TRANSITORIO.md',4:'INFORME_AND2_PRE_TRANSITORIO.md',
           30:'MATRIZ_ESPEJO_CORRIENTE.md',33:'INFORME_TENSIONES_RING5.md'}


def add(variant,group,path,label,kind=None):
    item = {'ruta':str(UNIT/path),'etiqueta':label}
    if kind:
        item['tipo']=kind
    assert Path(item['ruta']).is_file()
    variant['archivos'].setdefault(group,[]).append(item)


def candidates():
    for path in (CAT,GENERATOR,STATE):
        assert sha(path)==BACKUP[str(path)]['sha256'],path
    for link,(previous,replacement) in LINKS.items():
        assert os.readlink(link)==str(previous) and link.resolve(strict=True)==previous.resolve(strict=True)
        assert replacement.is_dir()

    catalog=json.loads(CAT.read_text())
    for activity in catalog['actividades']:
        n=activity['numero']
        if n not in REPORTS:
            continue
        v,=activity['variantes']
        add(v,'matriz' if n==30 else 'informe',REPORTS[n],'Evidencia Etapa 25A')
        if n in (3,4):
            name='NOR2' if n==3 else 'AND2'
            add(v,'pre',f'{name}/PRE_tt_27.spice','Banco transitorio esquemático nominal','texto')
            add(v,'pre',f'{name}/{name}_pre_waveforms.txt','Ondas transitorias pre','datos')
            add(v,'comparativa',f'{name}/formas_pre_post.svg','Transitorio pre/post nominal','grafica')
        elif n==33:
            add(v,'medidas','RING5_TENSIONES_TERMINALES.csv','Terminales D/G/S/B nominal y estrés','datos')
        else:
            assert v['carpeta']==str(OLD) and v['resultados']==str(OLD/'resultados')
            v['carpeta']=str(NEW)
            v['resultados']=str(NEW/'resultados')
            v['revision']='Espejo NMOS 1:1 · Work 2026-11-23 recuperado'
            v['alcance_extraccion']='Capacitiva concentrada · cthresh 0'
            for items in v['archivos'].values():
                for item in items:
                    original=Path(item['ruta'])
                    if OLD not in original.parents:
                        continue
                    actual=NEW/original.relative_to(OLD)
                    assert actual.is_file()
                    item['ruta']=str(actual)
            add(v,'informe','INFORME_RECONCILIACION_ESPEJO.md','Reconciliación y derivados')
            add(v,'manifiesto','Espejo/SHA256SUMS_REVISION_CANONICA.txt','Manifiesto adicional de recuperación')
            add(v,'klayout','Espejo/KLAYOUT_GDS_VERIFICACION.json','Lectura KLayout de la revisión recuperada')
            for task in v.get('reproducir',[]):
                assert task['tipo']=='copia'
                assert task['ruta'] in task['sha256']
                assert all(sha(NEW/name)==digest for name,digest in task['sha256'].items())
    (REG/'catalogo_propuesto.json').write_text(json.dumps(catalog,ensure_ascii=False,indent=2)+'\n')

    gen=GENERATOR.read_text()
    old = '''        "- La actividad 30 carece de una matriz formal separada y conserva las 16 diferencias históricas "
        "del manifiesto activo. Consulta el [registro previo]"
        "(Auditoria_Lanzador_20261124/validacion_20261124T195303Z.log).", "",'''
    new = '''        "",'''
    assert gen.count(old)==1
    (REG/'vistas_propuesto.py.txt').write_text(gen.replace(old,new))

    text=STATE.read_text()
    summary=(f'**Corte de evidencias tras la Etapa 25A.** Se mantienen las 27 actividades completas. La matriz de seguimiento '
             f'del PDF registra 201 criterios cumplidos y 42 con observaciones. Se acreditaron los transitorios pre-layout '
             f'de las actividades 3 y 4 y se recuperó el espejo 1:1 histórico de la actividad 30. RING5 presenta excursiones '
             f'de polaridad nominales frente a los rangos de validez de VGS/VDS, registradas en H-25A-01. '
             f'[Resumen]({UNIT}/RESUMEN_EJECUTIVO_ETAPA25A.md) · '
             f'[Seguimiento del PDF]({UNIT}/MATRIZ_CUMPLIMIENTO_ACTUALIZADA.csv)\n\n')
    first=text.index('\n\n')+2
    text=text[:first]+summary+text[first:]
    for n,name in REPORTS.items():
        pattern=rf'^\| {n} \| (.*) \|$'
        def update(match):
            rest=match[1]
            if n==30:
                rest=rest.replace(str(OLD),str(NEW))
            return f'| {n} | {rest} · [Etapa 25A]({UNIT/name}) |'
        text,count=re.subn(pattern,update,text,count=1,flags=re.M)
        assert count==1,n
    match=re.search(r'^\| \*\*30 · Espejo NMOS 1:1\*\* .*$',text,re.M)
    assert match and str(OLD) in match[0]
    new_line=match[0].replace(str(OLD),str(NEW))
    text=text[:match.start()]+new_line+text[match.end():]
    (REG/'estado_canonico_propuesto.md.txt').write_text(text)


def apply_local():
    for path in (CAT,GENERATOR):
        assert sha(path)==BACKUP[str(path)]['sha256']
    assert sha(STATE)==sha(REG/'estado_canonico_propuesto.md.txt')
    for link,(old,new) in LINKS.items():
        assert os.readlink(link)==str(old)
        assert new.is_dir()
    CAT.write_bytes((REG/'catalogo_propuesto.json').read_bytes())
    GENERATOR.write_bytes((REG/'vistas_propuesto.py.txt').read_bytes())
    for link,(_,new) in LINKS.items():
        temporary=link.with_name(link.name+'.etapa25a')
        temporary.symlink_to(os.path.relpath(new,link.parent),target_is_directory=True)
        temporary.replace(link)


def record():
    results=[]
    for entry in BACKUP.values():
        path=Path(entry['original'])
        changed=path in LINKS or entry['tipo']=='archivo' and sha(path)!=entry['sha256']
        if not changed:
            continue
        if path in LINKS:
            old,new=LINKS[path]
            assert path.resolve(strict=True)==new
            current=__import__('hashlib').sha256(os.fsencode(os.readlink(path))).hexdigest()
            results.append([path,'enlace',entry['sha256'],current,old,new])
        else:
            assert '/Espejo_Corriente_NMOS/' not in str(path)
            results.append([path,'archivo',entry['sha256'],sha(path),'',''])
    table(REG/'INTEGRACION.csv',['ruta','tipo','sha256_antes','sha256_despues','destino_anterior','destino_nuevo'],results)
    print(f'{len(results)} rutas actualizadas')


if __name__=='__main__':
    {'preparar':candidates,'aplicar':apply_local,'registrar':record}[sys.argv[1]]()
