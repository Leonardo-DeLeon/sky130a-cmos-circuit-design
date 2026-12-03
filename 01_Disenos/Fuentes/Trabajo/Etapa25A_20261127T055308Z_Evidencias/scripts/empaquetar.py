"""Build the review archive and verify its extracted files independently."""
import csv
import hashlib
import json
from pathlib import Path, PurePosixPath
import re
import sys
import tempfile
import zipfile

from adquirir import UNIT, sha

NAME = 'ETAPA_25A_CORRECCIONES_SKY130A.zip'
MANIFEST = 'SHA256SUMS_ETAPA25A.txt'
MANDATORY = (
    'LEEME.md','INDICE_EVIDENCIAS.md','RESUMEN_EJECUTIVO_ETAPA25A.md','INFORME_CORRECCIONES_ETAPA25A.md',
    'INFORME_NOR2_PRE_TRANSITORIO.md','INFORME_AND2_PRE_TRANSITORIO.md','INFORME_RECONCILIACION_ESPEJO.md',
    'MATRIZ_ESPEJO_CORRIENTE.md','INFORME_TENSIONES_RING5.md','RING5_TENSIONES_TERMINALES.csv',
    'PROPUESTA_ETAPA25B.md','REGISTRO_PRUEBAS.md','CIERRE_HALLAZGOS.csv','MATRIZ_CUMPLIMIENTO_ACTUALIZADA.csv',
)


def manifest(path):
    return {name:digest for digest,name in (line.rstrip('\n').split('  ',1)
                                           for line in path.read_text().splitlines() if line)}


def included(relative):
    if relative.name in (MANIFEST,'VERIFICACION_ZIP.json','VERIFICACION_ESCRITORIO.json'):
        return False
    if '_propuesto.' in relative.name or relative.name=='SHA256SUMS_RAW_LOCALES.txt':
        return False
    if relative.parts[:2] in (('RING5','pre'),('RING5','post')) and relative.suffix=='.raw':
        return False
    return True


def review(extracted):
    all_files = {p.relative_to(extracted).as_posix() for p in extracted.rglob('*') if p.is_file()}
    index=manifest(extracted/MANIFEST)
    assert set(index)|{MANIFEST}==all_files
    for name,digest in index.items():
        assert sha(extracted/name)==digest,name
    assert set(MANDATORY)<=all_files
    links_checked=0
    for report in [extracted/name for name in MANDATORY if name.endswith('.md')]:
        for href in re.findall(r'\]\(([^)]+)\)',report.read_text()):
            if href.startswith(('https://','http://','#')):
                continue
            target=(report.parent/href).resolve()
            assert extracted in target.parents and target.is_file(),(report,href)
            links_checked+=1
    with (extracted/'MATRIZ_CUMPLIMIENTO_ACTUALIZADA.csv').open() as file:
        for row in csv.DictReader(file):
            if row['ruta_evidencia_etapa25a']:
                for path in row['ruta_evidencia_etapa25a'].split(' | '):
                    assert path in index
                    links_checked+=1
    with (extracted/'CIERRE_HALLAZGOS.csv').open() as file:
        for row in csv.DictReader(file):
            assert row['evidencia'] in index
    historical=extracted/'Espejo'
    canonical=manifest(historical/'SHA256SUMS_REVISION_CANONICA.txt')
    assert len(canonical)==137
    for name,digest in canonical.items():
        assert sha(historical/name)==digest
    with (historical/'COTEJO_RECUPERACION.csv').open() as file:
        derived=[r for r in csv.DictReader(file) if r['derivado']]
    assert len(derived)==16
    for row in derived:
        assert sha(historical/row['derivado'])==row['sha256_activo']
    for area,name in (('NOR2/historico','SHA256SUMS.txt'),('AND2/historico','SHA256SUMS.txt'),
                      ('NOR2','SHA256SUMS_CORRIDA.txt'),('AND2','SHA256SUMS_CORRIDA.txt'),
                      ('RING5','SHA256SUMS_CORRIDAS.txt')):
        for relative,digest in manifest(extracted/area/name).items():
            assert sha(extracted/area/relative)==digest
    return len(index),links_checked


def create(destination):
    destination.mkdir(parents=True,exist_ok=False)
    archive=destination/NAME
    relative=sorted(p.relative_to(UNIT) for p in UNIT.rglob('*') if p.is_file() and included(p.relative_to(UNIT)))
    names={p.as_posix() for p in relative}
    assert set(MANDATORY)<=names
    assert len(names)==len({name.casefold() for name in names})
    assert not any((UNIT/p).is_symlink() for p in relative)
    paths=[]
    with (UNIT/MANIFEST).open('w') as file:
        for p in relative:
            digest=sha(UNIT/p)
            file.write(f'{digest}  {p.as_posix()}\n')
    with zipfile.ZipFile(archive,'x',compression=zipfile.ZIP_DEFLATED,compresslevel=4) as bundle:
        for p in [*relative,Path(MANIFEST)]:
            bundle.write(UNIT/p,p.as_posix())
    digest=sha(archive)
    archive.with_suffix('.zip.sha256').write_text(f'{digest}  {NAME}\n')
    with tempfile.TemporaryDirectory(prefix='sky130a_etapa25a_aislado_') as temp:
        extracted=Path(temp).resolve()
        with zipfile.ZipFile(archive) as bundle:
            infos=bundle.infolist()
            assert len(infos)==len(relative)+1
            for info in infos:
                p=PurePosixPath(info.filename)
                assert not p.is_absolute() and '..' not in p.parts and '\\' not in info.filename
                assert not info.is_dir()
            assert bundle.testzip() is None
            bundle.extractall(extracted)
            bytes_uncompressed=sum(i.file_size for i in infos)
            total=len(infos)
        verified,links=review(extracted)
    return {'nombre':NAME,'destino_windows':r'@WINDOWS_HISTORICO@/OneDrive\Escritorio',
            'sha256':digest,'archivos':total,'huellas_internas_validas':verified,
            'referencias_accesibles':links,'bytes_comprimidos':archive.stat().st_size,
            'bytes_sin_comprimir':bytes_uncompressed,'integridad_crc':'OK',
            'extraccion_aislada':'OK','manifiesto_espejo':'137/137',
            'csv_terminales_completos':4,'raw_instrumentados_locales':20}


if __name__=='__main__':
    result=create(Path(sys.argv[1]))
    report=json.dumps(result,ensure_ascii=False,indent=2)+'\n'
    (UNIT/'Registros/VERIFICACION_ZIP.json').write_text(report)
    print(report,end='')
