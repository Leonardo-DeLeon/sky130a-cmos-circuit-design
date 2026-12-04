#!/usr/bin/env python3
"""Cotejo de las huellas instanciadas del visor 3D contra los GDSII originales."""

import argparse
from collections import Counter
import csv
from functools import cache
import json
import os
from pathlib import Path
import re

import klayout.db as kdb

from geometria import digest
from validar_apartado_fisico import polygon

ROOT = Path(__file__).resolve().parents[2]


def region(top, layout, gds):
    index = layout.find_layer(*map(int, gds.split('/')))
    return kdb.Region(top.begin_shapes_rec(index)) if index is not None else kdb.Region()


def audit(record, source, support_layers):
    layout = kdb.Layout()
    layout.read(str(source))
    top = layout.top_cell()
    assert record['sha256'] == digest(source)
    assert top.name == record['top'] and layout.dbu == record['dbu']
    assert record['cells'] == layout.cells()
    assert record['bbox'] == [top.bbox().left, top.bbox().bottom, top.bbox().right, top.bbox().top]
    ids = {f'{layout.get_info(i).layer}/{layout.get_info(i).datatype}' for i in layout.layer_indices()}
    assert {shape['gds'] for shape in record['shapes']} <= ids
    assert len(top.called_cells()) == record['cells'] - 1

    @cache
    def placements(index):
        cell = layout.cell(index)
        return 1 + sum((inst.na or 1) * (inst.nb or 1) * placements(inst.cell_index)
                       for inst in cell.each_inst())

    assert record['instances'] == placements(top.cell_index())
    xor_area = 0
    counts = Counter()
    for gds in sorted(ids):
        source_region = region(top, layout, gds)
        rendered = [polygon(shape['rings']) for shape in record['shapes'] if shape['gds'] == gds]
        original = Counter(str(kdb.Polygon(p)) for p in source_region.each())
        assert original == Counter(map(str, rendered)), (top.name, gds)
        restored = kdb.Region()
        for shape in rendered:
            restored.insert(shape)
        xor_area += (source_region ^ restored).area()
        if gds in support_layers:
            lower, z0, z1 = support_layers[gds]
            footprints = region(top, layout, lower).merged()
            for shape in (s for s in record['shapes'] if s['gds'] == gds):
                footprint = polygon(shape['rings'])
                area = (kdb.Region(footprint) & footprints).area()
                assert area in (0, footprint.area()), (top.name, gds, 'contacto parcial')
                assert shape['low'] == (z1 if area else z0), (top.name, gds, 'cota del contacto')
                counts[gds, bool(area)] += 1
    assert xor_area == 0, top.name
    gates = region(top, layout, '65/20') & region(top, layout, '66/20')
    well = region(top, layout, '64/20')
    pm = (gates & well & region(top, layout, '94/20')).merged()
    nm = ((gates - well) & region(top, layout, '93/44')).merged()
    return {
        'top': top.name, 'sha256_gds': record['sha256'], 'dbu_um': layout.dbu,
        'celdas': layout.cells(), 'colocaciones_con_top': record['instances'],
        'grupos_3d': record['groups'], 'formas_instanciadas': len(record['shapes']),
        'terminales': record['terminals'], 'xor_dbu2': xor_area,
        'licon_difusion_tap': counts['66/44', False], 'licon_poly': counts['66/44', True],
        'via3_mim': counts['70/44', True], 'via4_mim': counts['71/44', True],
        'candidatos_pmos': pm.size(), 'candidatos_nmos': nm.size(),
    }


def check_stack(stack, layers):
    assert os.environ.get('PDK') == stack['pdk']
    pdk = Path(os.environ['PDK_ROOT']) / stack['pdk']
    for source in stack['sources'].values():
        if 'path' in source:
            assert digest(pdk / source['path']) == source['sha256'], source
    xs = (pdk / stack['sources']['xs']['path']).read_text()
    parameter = {name: float(number) for name, number in re.findall(r'(?m)^(\w+) = ([.\d]+)\s*$', xs)}
    ends = {}

    def layer(name, bottom, thickness):
        assert abs(layers[name]['zMin'] - bottom) < 1e-9, name
        assert abs(layers[name]['thickness'] - thickness) < 1e-9, name
        ends[name] = bottom + thickness
        assert abs(layers[name]['zMax'] - ends[name]) < 1e-9, name

    for name in ('deepwell', 'nwell', 'active', 'tap'):
        depth_param = {'deepwell': 'dnwell_depth', 'nwell': 'nwell_depth'}.get(name, 'sd_impl_depth')
        depth = parameter[depth_param]
        layer(name, -depth, depth)
    layer('poly', parameter['gox_thickness'], parameter['poly_thickness'])
    layer('licon', 0, parameter['bpsg_thickness'])
    layer('li', ends['licon'], parameter['li_thickness'])
    layer('mcon', ends['li'], parameter['ild2_thickness'] - parameter['li_thickness'])
    layer('met1', ends['mcon'], parameter['m1_thickness'])
    for i, next_gap in enumerate((.27, .42, .39, .505), 1):
        # El script XSection deja también el espesor metálico en la expresión de ILD.
        assert re.search(rf'(?m)^ild{i + 2}_thickness = {next_gap} \+ m{i}_thickness$', xs)
        layer(f'via{i}', ends[f'met{i}'], next_gap)
        layer(f'met{i + 1}', ends[f'via{i}'], parameter[f'm{i + 1}_thickness'])
    for name, metal in [('capm', 3), ('cap2m', 4)]:
        layer(f'mim{metal}', ends[f'met{metal}'] + parameter[f'{name}_diel_thickness'],
              parameter[f'{name}_thickness'])
    for c, a in [('licon', 'poly'), ('via3', 'mim3'), ('via4', 'mim4')]:
        assert abs(layers[c]['over']['zMin'] - ends[a]) < 1e-9, c


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('huellas', type=Path)
    parser.add_argument('salida', type=Path)
    args = parser.parse_args()
    data = ROOT / 'visor_web/datos'
    stack = json.loads((data / 'pila-sky130a.json').read_text())
    layers = {layer['id']: layer for layer in stack['layers']}
    check_stack(stack, layers)
    supports = {p['gds'][0]: (layers[p['over']['layer']]['gds'][0], p['zMin'], p['over']['zMin'])
                for p in layers.values() if 'over' in p}
    provenance = json.loads((data / 'procedencia.json').read_text())['layouts']
    findings = []
    for item in json.loads(args.huellas.read_text()):
        source = ROOT / provenance[item['sha256']]['refs'][0]['gds']
        findings.append(audit(item, source, supports))
    assert len(findings) == len(provenance) == 30
    with args.salida.open('w', newline='') as output:
        writer = csv.DictWriter(output, fieldnames=list(findings[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(findings)
    print(f'KLayout {kdb.__version__}, {len(findings)} GDSII originales, '
          f'{sum(row["formas_instanciadas"] for row in findings)} formas instanciadas, XOR = 0 DBU².')


if __name__ == '__main__':
    main()
