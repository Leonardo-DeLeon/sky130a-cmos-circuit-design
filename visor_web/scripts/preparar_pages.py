#!/usr/bin/env python3
"""Copia y comprueba los recursos estáticos del visor para GitHub Pages."""

import argparse
import hashlib
import json
from pathlib import Path
import shutil
from urllib.parse import quote, urlsplit
from urllib.request import urlopen

VIEWER = Path(__file__).resolve().parents[1]
FRONTEND = ('index.html', 'estilos.css', 'app.js', 'layout.js', 'layout3d.js', 'geometria3d.js',
            'webgl3d.js', 'datos/pila-sky130a.json', 'icon.svg', 'creditos.html',
            'licencias/Apache-2.0.txt')
DIRECTORIES = {'assets', 'layouts', 'actividades'}


def sha(data):
    return hashlib.sha256(data).hexdigest()


def json_at(root, name):
    return json.loads((root / name).read_bytes())


def records(value):
    if isinstance(value, list):
        for item in value:
            yield from records(item)
    if isinstance(value, dict):
        if 'url' in value:
            yield value
        for item in value.values():
            yield from records(item)


def static_files(viewer):
    data = viewer / 'datos'
    catalog = json_at(data, 'catalogo.json')
    provenance = json_at(data, 'procedencia.json')
    files = {Path(name) for name in FRONTEND}
    files.update({Path('datos/catalogo.json'), Path('datos/procedencia.json')})
    activity_files, layout_files, assets, schematics, plots = set(), set(), set(), set(), set()
    activities = catalog['activities']
    assert [item['id'] for item in activities] == [*range(1, 21), *range(27, 34)]
    count_variants = 0
    for item in activities:
        activity_files.add(item['file'])
        activity = json_at(data, item['file'])
        assert item['id'] == activity['id']
        count_variants += len(activity['variants'])
        for variant in activity['variants']:
            layout_files.update(layout['geometry'] for layout in variant['layouts'])
            schematics.update(schematic['view']['url'] for schematic in variant['schematics'])
            plots.update(plot['url'] for plot in variant['plots'])
        for record in records(activity):
            path = Path(record['url'])
            assert len(path.parts) == 2 and path.parts[0] == 'assets' and path.parts[1] != '..'
            payload = (data / path).read_bytes()
            assert len(payload) == record['bytes'] and sha(payload) == record['sha256'] == path.stem
            assets.add(record['url'])

    assert (count_variants, len(layout_files), len(schematics), len(plots), len(assets)) == (31, 30, 34, 149, 545)
    geometry = {item['url']: item['sha256'] for item in provenance['layouts'].values()}
    assert set(geometry) == layout_files
    for name, expected in geometry.items():
        assert sha((data / name).read_bytes()) == expected
    refs = activity_files | layout_files | assets
    for directory in DIRECTORIES:
        actual = {f'{directory}/{file.name}' for file in (data / directory).iterdir()}
        assert actual == {name for name in refs if name.startswith(directory + '/')}
    files.update(Path('datos') / name for name in refs)
    assert all((viewer / name).is_file() and not (viewer / name).is_symlink() for name in files)
    return sorted(files)


def prepare(destination):
    if destination.exists() and any(destination.iterdir()):
        raise ValueError(f'El destino debe estar vacío: {destination}')
    files = static_files(VIEWER)
    destination.mkdir(parents=True, exist_ok=True)
    (destination / '.nojekyll').touch()
    for name in files:
        output = destination / name
        output.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(VIEWER / name, output)

    manifest = [Path('.nojekyll'), *files]
    (destination / 'SHA256SUMS.txt').write_text(''.join(
        f'{sha((destination / name).read_bytes())}  {name.as_posix()}\n' for name in manifest),
        encoding='utf-8')
    return [*manifest, Path('SHA256SUMS.txt')]


def verify_http(destination, files, url):
    assert urlsplit(url).path == '/sky130a-cmos-circuit-design/', url
    mappings = {
        '.html': ('text/html',), '.css': ('text/css',),
        '.js': ('application/javascript', 'text/javascript', 'application/x-javascript'),
        '.json': ('application/json',), '.png': ('image/png',), '.svg': ('image/svg+xml',),
    }
    with urlopen(url, timeout=30) as response:
        assert response.status == 200 and response.read() == (destination / 'index.html').read_bytes()
    verified = 0
    url = url.rstrip('/') + '/'
    for name in files:
        if name == Path('.nojekyll'):
            continue
        with urlopen(url + quote(name.as_posix()), timeout=30) as response:
            payload = response.read()
            assert response.status == 200 and payload == (destination / name).read_bytes(), name
            if name.suffix in mappings:
                assert response.headers.get_content_type() in mappings[name.suffix], name
            verified += 1
    print(f'Archivo de entrada y {verified} recursos HTTP conformes bajo /sky130a-cmos-circuit-design/.')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('destino', type=Path)
    parser.add_argument('--verificar-url', help='Comprueba por HTTP una copia ya preparada')
    args = parser.parse_args()
    if args.verificar_url:
        files = [Path('.nojekyll'), *static_files(args.destino), Path('SHA256SUMS.txt')]
        verify_http(args.destino, files, args.verificar_url)
        return
    files = prepare(args.destino)
    size = sum((args.destino / name).stat().st_size for name in files)
    print(f'{len(files)} archivos, {size} bytes.')
    print('27 actividades, 31 variantes, 30 GDSII, 34 vistas, 149 gráficas, 545 activos.')


if __name__ == '__main__':
    main()
