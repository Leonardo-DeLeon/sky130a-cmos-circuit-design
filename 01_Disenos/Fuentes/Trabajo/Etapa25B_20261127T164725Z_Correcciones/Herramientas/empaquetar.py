"""Construye y verifica el ZIP auditable de las corridas definitivas."""
import argparse
import csv
from hashlib import sha256
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import xml.etree.ElementTree as ET
from zipfile import ZIP_DEFLATED, ZipFile

UNIT = Path(__file__).resolve().parents[1]


def contents():
    runs = [UNIT/s['corrida'] for s in json.loads((UNIT/'Registros/RESULTADOS.json').read_text()).values()]
    directories = [UNIT/name for name in ('Bancos','Registros','Integracion','Herramientas','Referencias_Digitales')]
    excluded = {'GUI_previa.log','DEC38_previa.svg','VALIDACION_ZIP.log','PUBLICACION_ZIP.log'}
    candidates = list(UNIT.glob('*.md')) + list(UNIT.glob('*.csv')) + [UNIT/'SHA256_BANCOS.txt']
    for directory in directories + runs:
        candidates.extend(p for p in directory.rglob('*') if p.is_file() and p.name not in excluded)
    for p in candidates:
        if p.is_symlink() or not p.stat().st_size:
            raise ValueError(f'Entrada vacía o enlace: {p}')
    return sorted(set(candidates))


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


def verify_manifest(path, root):
    for line in path.read_text().splitlines():
        expected, name = line.split('  ',1)
        assert digest(root/name)==expected, name


def verify(zipname, expected):
    with ZipFile(zipname) as archive, TemporaryDirectory(prefix='etapa25b_extraccion_') as d:
        root = Path(d)
        members = archive.infolist()
        assert archive.testzip() is None
        assert sorted(archive.namelist()) == sorted(expected)
        assert all(not x.filename.startswith('/') and '..' not in Path(x.filename).parts for x in members)
        archive.extractall(root)
        assert len(list(root.glob('Bancos/*/TB_*.sch')))==8
        assert len(list(root.glob('Corridas/*/ondas.raw')))==8
        verify_manifest(root/'SHA256SUMS.txt', root)
        verify_manifest(root/'SHA256_BANCOS.txt', root)
        verify_manifest(root/'Registros/REFERENCIAS_DIGITALES.sha256', root)
        for path in root.glob('Corridas/*/SHA256_ENTRADAS.txt'):
            verify_manifest(path,path.parent)
        for path in root.rglob('*'):
            if path.is_file() and path.suffix!='.raw':
                value = path.read_text(encoding='utf-8')
                if path.suffix=='.svg':
                    ET.parse(path)
                elif path.suffix=='.csv':
                    with path.open() as f:
                        assert list(csv.reader(f)), path
                elif path.suffix=='.json':
                    json.loads(value)
        print(f'Integridad ZIP OK. Extracción aislada: {d}')
        print('SHA256SUMS.txt, SHA256_BANCOS.txt, ocho manifiestos de entradas y referencias digitales verificados.')
        print(f'{len(members)} archivos, {len(members)-1} huellas internas, '
              f'{sum(x.file_size for x in members)} bytes sin comprimir, '
              f'{zipname.stat().st_size} bytes en ZIP.')
        return len(members), sum(x.file_size for x in members)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('zip',type=Path)
    args=parser.parse_args()
    files=contents()
    manifest=UNIT/'SHA256SUMS.txt'
    manifest.write_text(''.join(f'{digest(p)}  {p.relative_to(UNIT).as_posix()}\n' for p in files))
    with ZipFile(args.zip,'x',compression=ZIP_DEFLATED,compresslevel=7) as archive:
        for p in files+[manifest]:
            archive.write(p,p.relative_to(UNIT).as_posix())
    n,size=verify(args.zip,[p.relative_to(UNIT).as_posix() for p in files+[manifest]])
    h=digest(args.zip)
    args.zip.with_suffix('.zip.sha256').write_text(f'{h}  {args.zip.name}\n')
    print(f'SHA-256 externo: {h}')


if __name__=='__main__':
    main()
