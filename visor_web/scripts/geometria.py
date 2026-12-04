"""Serialización del GDSII en coordenadas enteras de la base de datos."""

from hashlib import sha256
from pathlib import Path
import re
import xml.etree.ElementTree as ET

import klayout.db as kdb


def digest(path):
    return sha256(Path(path).read_bytes()).hexdigest()


def coords(point):
    return [point.x, point.y]


def bounds(box):
    return [box.left, box.bottom, box.right, box.top]


def polygon_rings(polygon):
    return [
        [coords(p) for p in polygon.each_point_hull()],
        *[[coords(p) for p in polygon.each_point_hole(i)] for i in range(polygon.holes())],
    ]


def technology(path):
    """Conserva el orden y colores de las entradas exactas layer/datatype del PDK."""
    layers = {}
    for item in ET.parse(path).getroot().iter('properties'):
        match = re.fullmatch(r'(\d+/\d+)(?:@\d+)?', item.findtext('source', ''))
        if match and match[1] not in layers:
            key = match[1]
            layers[key] = {
                'id': key,
                'name': item.findtext('name').split(' - ')[0],
                'fill': item.findtext('fill-color'),
                'frame': item.findtext('frame-color'),
                'pattern': item.findtext('dither-pattern'),
                'order': len(layers),
            }
    return layers


def magic_ports(mag):
    """Lee las cajas de los puertos de Magic en µm (unidad SKY130A de 0.01 µm)."""
    lines = mag.read_text().splitlines()
    scale = 0.01
    ports = []
    label = None
    for line in lines:
        fields = line.split()
        if not fields:
            continue
        match fields[0]:
            case 'magscale':
                scale = 0.01 * int(fields[1]) / int(fields[2])
            case 'rlabel' | 'flabel':
                label = (fields[-1], fields[1], [int(v) * scale for v in fields[2:6]])
            case 'port' if label is not None:
                ports.append(label)
                label = None
    return ports


def verified_labels(labels, mag, dbu):
    ports = magic_ports(mag)
    # GDS text layers produced by Magic for the routing layers in this archive.
    magic_layers = {'poly': 66, 'locali': 67, 'metal1': 68, 'metal2': 69,
                    'metal3': 70, 'metal4': 71, 'metal5': 72}
    checks = []
    for layer, texts in labels.items():
        number, datatype = map(int, layer.split('/'))
        if datatype != 5:
            continue
        for text in texts:
            name, x, y, *_ = text
            for port, material, (left, bottom, right, top) in ports:
                if (name == port and number == magic_layers.get(material)
                        and left - dbu <= x * dbu <= right + dbu
                        and bottom - dbu <= y * dbu <= top + dbu):
                    checks.append([layer, name, x, y])
                    break
    return checks


def export_layout(gds, mag, styles):
    layout = kdb.Layout()
    layout.read(str(gds))
    top = layout.top_cell()
    if not top or top.bbox().empty():
        raise ValueError(f'GDSII sin un top físico único: {gds}')

    layer_ids = {}
    for index in layout.layer_indices():
        info = layout.get_info(index)
        layer_ids[index] = f'{info.layer}/{info.datatype}'

    cells = {}
    for cell in layout.each_cell():
        geometry, labels, instances = {}, {}, []
        for index, layer in layer_ids.items():
            for shape in cell.shapes(index).each():
                if shape.is_text():
                    t = shape.text
                    labels.setdefault(layer, []).append(
                        [t.string, *coords(t.trans.disp), t.trans.angle,
                         t.trans.is_mirror(), t.size, t.font, int(t.halign), int(t.valign)])
                    continue
                if shape.is_box():
                    record = ['b', bounds(shape.box)]
                elif shape.is_polygon() or shape.is_simple_polygon():
                    record = ['p', polygon_rings(shape.polygon)]
                elif shape.is_path():
                    path = shape.path
                    record = ['w', polygon_rings(path.polygon()),
                              [coords(p) for p in path.each_point()], path.width,
                              path.bgn_ext, path.end_ext, path.round]
                else:
                    raise ValueError(f'Forma GDSII sin representación: {gds} {shape}')
                geometry.setdefault(layer, []).append(record)
        for inst in cell.each_inst():
            t = inst.cplx_trans
            instances.append({
                'cell': inst.cell.name, 'at': coords(t.disp), 'angle': t.angle,
                'mirror': t.is_mirror(), 'mag': t.mag,
                'na': inst.na, 'nb': inst.nb, 'a': coords(inst.a), 'b': coords(inst.b),
            })
        cells[cell.name] = {'bbox': bounds(cell.bbox()), 'geometry': geometry,
                            'texts': labels, 'instances': instances}

    terminal_labels = verified_labels(cells[top.name]['texts'], mag, layout.dbu)
    return {
        'version': 1, 'sha256': digest(gds), 'top': top.name, 'dbu': layout.dbu,
        'bbox': bounds(top.bbox()), 'cells': cells, 'terminals': terminal_labels,
        'layers': sorted((styles[key] for key in layer_ids.values()), key=lambda s: s['order']),
    }
