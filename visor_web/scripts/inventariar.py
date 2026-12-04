#!/usr/bin/env python3
"""Escribe inventario, totales y manifiesto de la etapa 30A."""

import csv
from collections import defaultdict
from hashlib import sha256
from pathlib import Path

VIEWER = Path(__file__).resolve().parents[1]
ROOT = VIEWER.parent
VALIDACION = VIEWER / 'validacion'


def include(path):
    return (path.is_file() and '__pycache__' not in path.parts and path.suffix != '.pyc'
            and path.name not in {'INVENTARIO_RECURSOS.csv', 'SHA256SUMS.txt', 'TAMANOS.csv'})


def main():
    files = sorted(path for path in VIEWER.rglob('*') if include(path))
    summary = defaultdict(lambda: [0, 0])
    with (VALIDACION / 'INVENTARIO_RECURSOS.csv').open('w', newline='') as handle:
        writer = csv.writer(handle)
        writer.writerow(['ruta', 'grupo', 'bytes', 'sha256'])
        for path in files:
            relative = path.relative_to(VIEWER)
            section = (relative.parts[1] if relative.parts[0] == 'datos' and len(relative.parts) > 2
                       else relative.parts[0] if len(relative.parts) > 1 else 'interfaz y documentación')
            size = path.stat().st_size
            summary[section][0] += 1
            summary[section][1] += size
            writer.writerow([relative, section, size, sha256(path.read_bytes()).hexdigest()])
    with (VALIDACION / 'TAMANOS.csv').open('w', newline='') as handle:
        writer = csv.writer(handle)
        writer.writerow(['grupo', 'archivos', 'bytes'])
        for section, counts in sorted(summary.items()):
            writer.writerow([section, *counts])
        writer.writerow(['Total', len(files), sum(t[1] for t in summary.values())])
    files += [VALIDACION / 'INVENTARIO_RECURSOS.csv', VALIDACION / 'TAMANOS.csv']
    (VIEWER / 'SHA256SUMS.txt').write_text(''.join(
        f'{sha256(path.read_bytes()).hexdigest()}  {path.relative_to(ROOT)}\n' for path in sorted(files)))


if __name__ == '__main__':
    main()
