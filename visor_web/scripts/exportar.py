#!/usr/bin/env python3
"""Construye un recurso estático por contenido, a partir del catálogo validado."""

import argparse
import csv
from hashlib import sha256
import io
import json
import os
from pathlib import Path
import re
import subprocess
import tempfile

import klayout.db as kdb

from geometria import digest, export_layout, technology, verified_labels

ROOT = Path(__file__).resolve().parents[2]
CATALOG = '06_Visor_Circuitos/catalogo.json'
MATRIX = '04_Documentacion/MATRIZ_CUMPLIMIENTO_FINAL.csv'
GUIDE = '04_Documentacion/GUIA_DEMOSTRACION_27_ACTIVIDADES.md'
LAYER_MAP = '07_Entorno/Capas/sky130A.lyp'
MANIFEST = '05_Manifiestos/SHA256SUMS_PUBLICACION.txt'
BASE = '78bb686c97c01d7411e6e124a90603aa95e89d85'
PDF_SHA = 'bbdde7a0815a6c6e3df0b8aeac725788554c836102cd0115417d5423d5420fa7'
CATEGORIES = ['Compuertas lógicas', 'Circuitos combinacionales',
              'Circuitos secuenciales', 'Circuitos analógicos CMOS']
CODES = dict(zip(
    [*range(1, 21), *range(27, 34)],
    'INV NAND2 NOR2 AND2 OR2 XOR2 XNOR2 NAND4 NOR4 MUX4 DEC38 HALF_ADDER FULL_ADDER '
    'RCA4 CMP2 CMP4 LATCH_SR DFF_MS JK_FF CONTADOR4 INV_AMP CS_TRIODE_LOAD '
    'SOURCE_FOLLOWER ESPEJO_NMOS CURRENT_SOURCE OPAMP_2STAGE RING5'.split(), strict=True))
ACADEMIC_DOCUMENTS = {CATALOG, MATRIX, GUIDE, *(f'01_Disenos/{n:02}.md' for n in CODES)}
NAMES = dict(zip(CODES, [
    'Inversor CMOS', 'NAND de dos entradas', 'NOR de dos entradas', 'AND de dos entradas',
    'OR de dos entradas', 'XOR de dos entradas', 'XNOR de dos entradas', 'NAND de cuatro entradas',
    'NOR de cuatro entradas', 'Multiplexor 4:1', 'Decodificador 3 a 8', 'Medio sumador',
    'Sumador completo', 'Sumador de 4 bits', 'Comparador de 2 bits', 'Comparador de 4 bits',
    'Latch SR CMOS', 'Flip-flop D maestro-esclavo', 'Flip-flop JK', 'Contador síncrono de 4 bits',
    'Inversor como amplificador', 'Amplificador de fuente común', 'Seguidor de fuente',
    'Espejo de corriente', 'Fuente de corriente CMOS', 'Operacional de dos etapas',
    'Oscilador en anillo',
], strict=True))
DESCRIPTIONS = dict(zip(CODES, [
    'Inversor PMOS/NMOS. Curva de transferencia, niveles lógicos y respuesta transitoria.',
    'NAND CMOS de cuatro transistores. Tabla de verdad y conmutación con una entrada fija.',
    'NOR CMOS complementaria. Revisión compacta con evaluación de cuatro combinaciones.',
    'AND de dos entradas mediante NAND e inversor. Revisión compacta de octubre de 2026.',
    'OR de dos entradas mediante NOR e inversor. Verificación de la tabla de verdad asentada.',
    'Comparación de topologías XOR a nivel transistor mediante área, tabla de verdad y retardo.',
    'XNOR CMOS de dos entradas. Niveles asentados y pulso asociado al cambio simultáneo de A y B.',
    'Efecto del dimensionamiento y el apilamiento de NMOS en una NAND de cuatro entradas.',
    'Dimensionamiento y capacitancia de entrada en una NOR CMOS de cuatro entradas.',
    'Selección jerárquica de uno de cuatro datos con celdas MUX2.',
    'Integración de compuertas con un predecodificador AB. Selección one-hot en régimen asentado.',
    'Half Adder de un bit. Salidas de suma y acarreo para cuatro combinaciones.',
    'Full Adder de un bit. Suma, propagación de acarreo y pulso transitorio en Cout.',
    'Ripple Carry Adder de cuatro bits. Propagación del acarreo a través de cuatro etapas.',
    'Comparación binaria de dos bits mediante salidas de mayor, igual y menor.',
    'Comparación jerárquica de cuatro bits con prioridad para el bloque más significativo.',
    'Memoria CMOS con set, reset, retención y condición prohibida.',
    'Flip-flop D con arquitectura maestro-esclavo y captura en el flanco ascendente.',
    'Flip-flop JK. Inicialización, retención y conmutación en el flanco ascendente.',
    'Contador binario de cuatro bits con reloj común, reset síncrono y desbordamiento.',
    'Caracterización del inversor CMOS en la región analógica mediante polarización y respuesta en frecuencia.',
    'Ganancia de tensión de una etapa de fuente común. Comparación de carga integrada y resistencia externa.',
    'Seguidor NMOS para adaptación de impedancias. Ganancia, impedancia de salida y comportamiento bajo carga.',
    'Espejo NMOS 1:1. Corriente de referencia, corriente copiada y margen de cumplimiento.',
    'Fuente PMOS con corriente controlada por VBIAS. Caracterización frente a tensión de salida y carga.',
    'Entrada diferencial y segunda etapa de fuente común. Ganancia, compensación y estabilidad.',
    'Anillo de cinco inversores con buffer de salida. Frecuencia de oscilación y retardo de propagación.',
], strict=True))
GRAPHICS = {'.svg', '.png', '.jpg', '.webp'}
PREFERRED_PLOTS = {1: 'VTC.svg', 2: 'transitorio.svg', 10: 'MUX4_pre_post_selectores.svg',
                   11: 'transicion_000_111.svg', 13: 'conmutacion_acarreo.svg',
                   20: 'acarreos_pre_post.svg', 27: 'bode_magnitud.svg',
                   32: 'bode_abierto.svg', 33: 'comparacion_estacionaria.svg'}


def dump(path, data):
    path.write_text(json.dumps(data, ensure_ascii=False, separators=(',', ':')) + '\n')


def read_manifest():
    return {line[66:]: line[:64] for line in (ROOT / MANIFEST).read_text().splitlines()}


def academic_document(path):
    return subprocess.check_output(['git', 'show', f'{BASE}:{path}'], cwd=ROOT)


def source_digest(path):
    if path in ACADEMIC_DOCUMENTS:
        return sha256(academic_document(path)).hexdigest()
    return digest(ROOT / path)


def category(number):
    return sum(number > last for last in (7, 16, 20))


def default_plot(number, item):
    return item['name'] != PREFERRED_PLOTS.get(number), item['phase'] != 'Pre y post-layout'


def verified_log(path, key):
    lines = path.read_text(errors='replace').splitlines()
    if key == 'drc':
        matches = [line.strip() for line in lines if re.fullmatch(
            r'\s*(?:AUDIT_DRC|(?:(?:GDS_)?DRC(?:_GDS)?_COUNT))(?:=|\s+(?:\S+\s+)?)(\d+)\s*', line)]
        counts = [int(re.search(r'\d+$', line)[0]) for line in matches]
        return {'ok': bool(counts) and not any(counts),
                'result': f'{sum(counts)} violaciones' if counts else 'Consultar registro',
                'lines': matches}
    final = [line.strip() for line in lines if line.strip().startswith('Final result:')]
    unique = bool(final) and final[-1] == 'Final result: Circuits match uniquely.'
    return {'ok': unique, 'result': 'Coincidencia única' if unique else 'Consultar registro',
            'lines': final[-1:]}


class Builder:
    def __init__(self, output, xschem, scratch):
        self.output = output
        self.xschem = xschem
        self.scratch = scratch
        self.manifest = read_manifest()
        self.streams = {}
        self.schematic_views = {}
        self.resource_hashes = {}

        pdk = os.environ.get('PDK', 'sky130A')
        if pdk != 'sky130A':
            raise ValueError('Se requiere PDK=sky130A')
        self.env = {**os.environ, 'PDK': pdk}
        self.env.pop('DISPLAY', None)
        tech = Path(self.env['PDK_ROOT']) / pdk / 'libs.tech/klayout/tech/sky130A.lyp'
        self.layer_hash = digest(tech)
        if self.layer_hash != self.source(LAYER_MAP):
            raise ValueError('El mapa de capas del PDK difiere del catálogo validado')
        self.styles = technology(tech)
        for name in ('assets', 'layouts', 'actividades'):
            (self.output / name).mkdir(parents=True, exist_ok=True)
        self.rc = self.scratch / 'xschemrc'
        self.rc.write_text((ROOT / '07_Entorno/xschemrc').read_text() + '''
set XSCHEM_LIBRARY_PATH "$env(SKY130_SYMBOLS):$XSCHEM_LIBRARY_PATH"
''')

    def source(self, path):
        if path not in self.resource_hashes:
            p = Path(path)
            if p.is_absolute() or '..' in p.parts:
                raise ValueError(f'Ruta no relativa en el catálogo: {path}')
            check = source_digest(path)
            if check != self.manifest.get(path):
                raise ValueError(f'El SHA-256 del origen difiere del manifiesto validado: {path}')
            self.resource_hashes[path] = check
        return self.resource_hashes[path]

    def asset(self, path, source_record=None):
        check = digest(path)
        key = f'assets/{check}{path.suffix.lower()}'
        target = self.output / key
        if not target.exists():
            target.write_bytes(path.read_bytes())
        if digest(target) != check:
            raise ValueError(f'Recurso generado alterado: {target}')
        record = {'url': key, 'sha256': check, 'bytes': target.stat().st_size}
        if source_record:
            record.update(source_record)
        return record

    def evidence(self, item):
        path = item['ruta']
        self.source(path)
        return self.asset(ROOT / path, {'source': path, 'name': Path(path).name,
                                       'label': item.get('etiqueta') or Path(path).name})

    def schematic(self, sch, files):
        result = self.evidence(sch)
        stem = Path(sch['ruta']).stem
        archived = next((entry for entry in files.get('vista', [])
                         if Path(entry['ruta']).stem == stem
                         and Path(entry['ruta']).suffix.lower() in GRAPHICS), None)
        if archived:
            view = {**self.evidence(archived), 'kind': 'Vista Xschem archivada'}
        else:
            key = sch['ruta']
            if key not in self.schematic_views:
                design = ROOT / Path(key).parent
                target = self.scratch / (result['sha256'] + '.svg')
                symbols = {str((ROOT / entry['ruta']).parent) for group in ('simbolo', 'dependencias', 'esquema')
                           for entry in files.get(group, []) if Path(entry['ruta']).suffix in ('.sch', '.sym')}
                env = {**self.env, 'SKY130_DESIGN': str(design), 'SKY130_SCRATCH': str(self.scratch),
                       'SKY130_SYMBOLS': ':'.join([str(design), *sorted(symbols - {str(design)})])}
                # Xschem opens only the committed schematic. No netlist or simulation command.
                log = subprocess.run(
                    [self.xschem, '-x', '--rcfile', str(self.rc), '--command',
                     f'xschem zoom_full; xschem print svg {{{target}}}; exit', str(ROOT / key)],
                    cwd=self.scratch, env=env, capture_output=True, text=True, check=True, timeout=30)
                if (not target.is_file() or target.stat().st_size < 1000
                        or re.search(r'(missing symbol|symbol.*not found|symbol not found)', log.stderr + log.stdout, re.I)
                        or re.search(r'(MISSING SYMBOL|SYMBOL NOT FOUND)', target.read_text(), re.I)):
                    raise ValueError(f'Vista Xschem incompleta para {key}: {log.stderr} {log.stdout}')
                self.schematic_views[key] = self.asset(target, {'source': key, 'name': stem + '.svg',
                                                               'kind': 'Vista generada con Xschem'})
            view = self.schematic_views[key]
        return {**result, 'view': view}

    def stream(self, gds, files, ref):
        binary = self.evidence(gds)
        key = binary['sha256']
        stem = Path(binary['source']).stem
        mag = self.evidence(next(entry for entry in files['layout'] if Path(entry['ruta']).stem == stem))
        if key not in self.streams:
            data = export_layout(ROOT / binary['source'], ROOT / mag['source'], self.styles)
            url = f'layouts/{key}.json'
            dump(self.output / url, data)
            self.streams[key] = {'data': data, 'url': url, 'refs': [], 'sha256': digest(self.output / url)}
        resource = self.streams[key]
        data = resource['data']
        if data['terminals'] != verified_labels(data['cells'][data['top']]['texts'],
                                                 ROOT / mag['source'], data['dbu']):
            raise ValueError(f'Los puertos verificados difieren para el mismo GDSII: {binary["source"]}')
        resource['refs'].append({**ref, 'gds': binary['source'], 'magic': mag['source']})
        return {'binary': binary, 'magic': mag, 'geometry': resource['url'],
                'top': data['top'], 'dbu': data['dbu'], 'bbox': data['bbox'],
                'cells': len(data['cells']), 'layers': len(data['layers']),
                'terminals': len(data['terminals'])}

    def variant(self, number, original, index, summary):
        files = original['archivos']
        variant = original['nombre']
        options = {key: [self.evidence(item) for item in files.get(key, [])]
                   for key in ('medidas', 'informe', 'manifiesto', 'matriz')}
        for key in ('drc', 'lvs'):
            options[key] = [{**self.evidence(item), **verified_log(ROOT / item['ruta'], key)}
                            for item in files.get(key, [])]
        records = {}
        for key, phase in [('comparativa', 'Pre y post-layout'), ('pre', 'Pre-layout'), ('post', 'Post-layout')]:
            for item in files.get(key, []):
                if Path(item['ruta']).suffix.lower() in GRAPHICS:
                    record = self.evidence(item)
                    records.setdefault(record['sha256'], {**record, 'phase': phase})
        return {
            'name': variant, 'role': original['rol'], 'revision': original.get('revision', ''),
            'note': original.get('nota', ''), 'limits': original.get('limitaciones', ''),
            'conditions': original.get('condiciones_nominales', ''),
            'extraction': original.get('alcance_extraccion', ''),
            'summary': summary if original['rol'] == 'definitiva' else '',
            'schematics': [self.schematic(item, files) for item in files.get('esquema', [])],
            'plots': sorted(records.values(), key=lambda item: default_plot(number, item)),
            'layouts': [self.stream(item, files, {'number': number, 'variant': index, 'name': variant})
                        for item in files.get('gds', [])],
            **options,
        }

    def build(self):
        for path in (CATALOG, MATRIX, GUIDE):
            self.source(path)
        original = json.loads(academic_document(CATALOG))['actividades']
        summary = {int(row['actividad']): row['evidencia_y_resultado'].removeprefix(
            'Contenido e identidad de la revisión; ')
            for row in csv.DictReader(io.StringIO(academic_document(MATRIX).decode('utf-8'))) if row['criterio'] == '2'}
        activities = []
        for activity in original:
            n = activity['numero']
            self.source(f'01_Disenos/{n:02}.md')
            base = {'id': n, 'code': CODES[n], 'name': NAMES[n], 'category': category(n),
                    'description': DESCRIPTIONS[n], 'file': f'actividades/{n:02}.json',
                    'search': [variant['nombre'] for variant in activity['variantes']]}
            variants = [self.variant(n, variant, i, summary[n])
                        for i, variant in enumerate(activity['variantes'])]
            default = next(i for i, variant in enumerate(variants) if variant['role'] == 'definitiva')
            dump(self.output / base['file'], {**base, 'variants': variants, 'default': default})
            activities.append(base)
            print(f'{n:02} {CODES[n]:16} {len(variants)} variante(s)', flush=True)
        assert [a['id'] for a in activities] == list(CODES)
        streams = {key: {k: v for k, v in item.items() if k != 'data'}
                   for key, item in self.streams.items()}
        dump(self.output / 'catalogo.json', {'release': 'v1.0.0', 'commit': BASE, 'pdk': 'sky130A',
             'klayout': kdb.__version__, 'categories': CATEGORIES, 'activities': activities,
             'shared': {key: item['refs'] for key, item in streams.items()
                        if len({ref['number'] for ref in item['refs']}) > 1}})
        dump(self.output / 'procedencia.json', {'commit': BASE, 'pdf_sha256': PDF_SHA,
             'layers': {'source': LAYER_MAP, 'sha256': self.layer_hash}, 'layouts': streams,
             'sources': dict(sorted(self.resource_hashes.items()))})


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, default=ROOT / 'visor_web/datos')
    parser.add_argument('--xschem', default=os.environ.get('SKY130_XSCHEM', 'xschem'))
    args = parser.parse_args()
    with tempfile.TemporaryDirectory(prefix='sky130-visor-xschem-') as scratch:
        Builder(args.output.resolve(), args.xschem, Path(scratch)).build()


if __name__ == '__main__':
    main()
