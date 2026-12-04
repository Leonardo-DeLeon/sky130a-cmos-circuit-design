#!/usr/bin/env python3
"""Reconstruye los datos web en KLayout y coteja la revisión académica."""

import argparse
from collections import Counter
import csv
import json
from pathlib import Path
import subprocess

import klayout.db as kdb

from exportar import BASE, CATALOG, LAYER_MAP, ROOT, academic_document, read_manifest, source_digest
from geometria import digest, technology


def load(path):
    return json.loads(path.read_text())


def polygon(rings):
    hull, *holes = rings
    result = kdb.Polygon([kdb.Point(*point) for point in hull])
    for hole in holes:
        result.insert_hole([kdb.Point(*point) for point in hole])
    return result


def rebuild(data):
    layout = kdb.Layout()
    layout.dbu = data['dbu']
    cells = {name: layout.create_cell(name) for name in data['cells']}
    layers = {entry['id']: layout.layer(*map(int, entry['id'].split('/'))) for entry in data['layers']}
    for name, cell in data['cells'].items():
        dst = cells[name]
        for layer, records in cell['geometry'].items():
            for kind, values, *path in records:
                if kind == 'b':
                    shape = kdb.Box(*values)
                elif kind == 'w':
                    points, width, begin, end, rounded = path
                    shape = kdb.Path([kdb.Point(*p) for p in points], width, begin, end, rounded)
                    assert shape.polygon() == polygon(values), f'Contorno de PATH distinto en {name}'
                else:
                    assert kind == 'p', kind
                    shape = polygon(values)
                dst.shapes(layers[layer]).insert(shape)
        for layer, records in cell['texts'].items():
            for value, x, y, angle, mirror, size, font, halign, valign in records:
                text = kdb.Text(value, kdb.Trans(angle, mirror, x, y), size, font)
                text.halign = kdb.HAlign(halign)
                text.valign = kdb.VAlign(valign)
                dst.shapes(layers[layer]).insert(text)
        for ref in cell['instances']:
            trans = kdb.ICplxTrans(ref['mag'], ref['angle'], ref['mirror'], *ref['at'])
            child = cells[ref['cell']].cell_index()
            inst = (kdb.CellInstArray(child, trans, kdb.Vector(*ref['a']), kdb.Vector(*ref['b']),
                                     ref['na'], ref['nb']) if ref['na'] and ref['nb']
                    else kdb.CellInstArray(child, trans))
            dst.insert(inst)
    return layout


def layer_ids(layout):
    return {(layout.get_info(i).layer, layout.get_info(i).datatype): i for i in layout.layer_indices()}


def shapes(cell, index):
    return Counter(shape.to_s() for shape in cell.shapes(index).each())


def instances(cell):
    return Counter((inst.cell.name, str(inst.cplx_trans), inst.na, inst.nb, str(inst.a), str(inst.b))
                   for inst in cell.each_inst())


def audit_layout(data, gds, styles):
    original = kdb.Layout()
    original.read(str(gds))
    web = rebuild(data)
    root = original.top_cell()
    assert root.name == data['top'] == web.top_cell().name, gds
    assert original.dbu == data['dbu'] == web.dbu, gds
    assert data['bbox'] == [root.bbox().left, root.bbox().bottom, root.bbox().right, root.bbox().top], gds
    assert sorted(data['cells']) == sorted(cell.name for cell in original.each_cell()), gds
    source_layers, web_layers = layer_ids(original), layer_ids(web)
    assert source_layers.keys() == web_layers.keys(), gds
    assert {layer['id']: layer for layer in data['layers']} == {
        f'{number}/{purpose}': styles[f'{number}/{purpose}'] for number, purpose in source_layers}, gds
    geometries, texts, placements = 0, 0, 0
    for original_cell in original.each_cell():
        web_cell = web.cell(original_cell.name)
        box = original_cell.bbox()
        assert data['cells'][original_cell.name]['bbox'] == [box.left, box.bottom, box.right, box.top]
        assert box == web_cell.bbox(), (gds, original_cell.name)
        assert instances(original_cell) == instances(web_cell), (gds, original_cell.name)
        placements += sum(instances(original_cell).values())
        for key, orig_index in source_layers.items():
            assert shapes(original_cell, orig_index) == shapes(web_cell, web_layers[key]), (
                gds, original_cell.name, key)
            geometries += sum(not shape.is_text() for shape in original_cell.shapes(orig_index).each())
            texts += sum(shape.is_text() for shape in original_cell.shapes(orig_index).each())
    differences = 0
    for layer, orig_index in source_layers.items():
        orig_region = kdb.Region(root.begin_shapes_rec(orig_index))
        web_region = kdb.Region(web.top_cell().begin_shapes_rec(web_layers[layer]))
        differences += (orig_region ^ web_region).area()
        assert (orig_region ^ web_region).is_empty(), (gds, layer)
    return {
        'top': root.name, 'celdas': original.cells(), 'capas': len(source_layers), 'dbu_um': original.dbu,
        'bbox_dbu': ' '.join(str(v) for v in data['bbox']),
        'ancho_um': f'{root.bbox().width() * original.dbu:.9g}',
        'alto_um': f'{root.bbox().height() * original.dbu:.9g}', 'formas_locales': geometries,
        'textos_GDS': texts, 'instancias_locales': placements,
        'terminales_visibles': len(data['terminals']), 'xor_dbu2': differences,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--datos', type=Path, default=ROOT / 'visor_web/datos')
    parser.add_argument('--csv', type=Path, default=ROOT / 'visor_web/validacion/COTEJO_GDS.csv')
    args = parser.parse_args()
    styles = technology(ROOT / LAYER_MAP)
    provenance = load(args.datos / 'procedencia.json')
    historic = read_manifest()
    base = json.loads(academic_document(CATALOG))['actividades']
    catalog = load(args.datos / 'catalogo.json')
    assert [entry['numero'] for entry in base] == [entry['id'] for entry in catalog['activities']]
    expected = Counter((a['numero'], i, item['ruta']) for a in base
                       for i, v in enumerate(a['variantes']) for item in v['archivos'].get('gds', []))
    listed = Counter((ref['number'], ref['variant'], ref['gds']) for resource in provenance['layouts'].values()
                     for ref in resource['refs'])
    assert expected == listed
    assert set(p.name for p in (args.datos / 'layouts').glob('*.json')) == {
        Path(row['url']).name for row in provenance['layouts'].values()}
    assert source_hashes_ok(provenance, historic)
    historical_gds = {row['gds']: row for row in csv.DictReader(
        (ROOT / '04_Documentacion/Registros/Etapa26/GDS_API.csv').open())}
    rows = []
    for sha, resource in provenance['layouts'].items():
        target = args.datos / resource['url']
        assert digest(target) == resource['sha256'], target
        data = load(target)
        assert data['sha256'] == sha, target
        ref_gds = resource['refs'][0]['gds']
        result = audit_layout(data, ROOT / ref_gds, styles)
        for ref in resource['refs']:
            assert sha == historic[ref['gds']] == digest(ROOT / ref['gds']), ref
            history_row = historical_gds.get(ref['gds'])
            if history_row:
                assert (history_row['tops'], int(history_row['celdas']),
                        int(history_row['capas']), float(history_row['dbu'])) == (
                            result['top'], result['celdas'], result['capas'], result['dbu_um']), ref
            rows.append({'actividad': ref['number'], 'variante': ref['name'], 'origen': ref['gds'],
                         'sha256_gds': sha, 'sha256_json': resource['sha256'], **result,
                         'cotejo_etapa26': 'Coincide' if history_row else 'Variante fuera de registro',
                         'resultado': 'Conforme'})
    rows.sort(key=lambda r: r['actividad'])
    with args.csv.open('w', newline='') as dest:
        writer = csv.DictWriter(dest, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)

    assert all_source_files_match(ROOT)
    count = validate_assets(args.datos, historic)
    print(f'KLayout {kdb.__version__}')
    print(f'{len(base)} actividades, {len(rows)} referencias, {len(provenance["layouts"])} GDSII únicos')
    print('DBU, límites, capas, jerarquía, coordenadas, textos y XOR conformes')
    print(f'{count} recursos cotejados. Fuentes de diseño y evidencia intactas frente a Git y SHA-256')


def source_hashes_ok(provenance, historic):
    return all(source_digest(name) == value == historic[name]
               for name, value in provenance['sources'].items())


def all_source_files_match(root):
    ancestor = subprocess.run(['git', 'merge-base', '--is-ancestor', BASE, 'HEAD'], cwd=root)
    if ancestor.returncode != 0:
        return False
    result = subprocess.run(
        ['git', 'diff', '--no-ext-diff', '--exit-code', BASE, '--',
         '01_Disenos/Fuentes', '04_Documentacion/Evidencias', '04_Documentacion/Evidencia_guia',
         '07_Entorno', '08_Scripts'],
        cwd=root,
    )
    return result.returncode == 0


def validate_assets(folder, historic):
    cited = set()

    def visit(data):
        if isinstance(data, list):
            for value in data:
                visit(value)
        if isinstance(data, dict):
            url = data.get('url', '')
            if url.startswith('assets/'):
                path = folder / url
                assert path.is_file() and path.stat().st_size == data['bytes'], url
                assert data['sha256'] == path.stem and digest(path) == path.stem, url
                if data.get('kind') != 'Vista generada con Xschem':
                    assert data['sha256'] == historic[data['source']], data['source']
                cited.add(path)
            for value in data.values():
                visit(value)

    for path in (folder / 'actividades').glob('*.json'):
        visit(load(path))
    assert cited == set((folder / 'assets').iterdir()), 'Recursos sin referencia'
    return len(cited)


if __name__ == '__main__':
    main()
