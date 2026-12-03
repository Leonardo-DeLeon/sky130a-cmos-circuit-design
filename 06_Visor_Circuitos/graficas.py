"""Construye vistas SVG de dos columnas numéricas de datos guardados."""
import csv
import gzip
from html import escape
import math
from pathlib import Path
import tempfile

def table_type(path):
    name = path.name.lower()
    if name.endswith(".gz"):
        name = name[:-3]
    return Path(name).suffix


def is_table(path):
    return table_type(path) in (".csv", ".tsv", ".dat", ".txt")


def table_rows(source, kind):
    sample = source.readline()
    source.seek(0)
    if kind == ".csv":
        return csv.reader(source)
    if "\t" in sample:
        return csv.reader(source, delimiter="\t")
    return (line.split() for line in source)


def numeric_pair(row, x_index, y_index):
    try:
        x, y = float(row[x_index]), float(row[y_index])
    except (ValueError, IndexError):
        return None
    if math.isfinite(x) and math.isfinite(y):
        return x, y
    return None


def generate_svg(source_path, menu):
    opener = gzip.open if source_path.suffix == ".gz" else open
    with opener(source_path, "rt", encoding="utf-8-sig", errors="replace") as source:
        rows = table_rows(source, table_type(source_path))
        first = next((row for row in rows if any(value.strip() for value in row)), [])
        if len(first) < 2:
            raise ValueError("La tabla necesita al menos dos columnas.")
        if numeric_pair(first, 0, 1) is not None:
            source.seek(0)
            rows = table_rows(source, table_type(source_path))
            labels = [f"Columna {n}" for n in range(1, len(first) + 1)]
        else:
            labels = [name.strip() or f"Columna {n}" for n, name in enumerate(first, 1)]
        choices = dict(enumerate(labels, 1))
        x = menu("Columna para el eje X", choices)
        if x is None:
            return None
        y = menu("Columna para el eje Y", {n: label for n, label in choices.items() if n != x})
        if y is None:
            return None
        pairs = [pair for row in rows if (pair := numeric_pair(row, x - 1, y - 1)) is not None]
    if len(pairs) < 2:
        raise ValueError("Las columnas elegidas requieren al menos dos pares numéricos finitos.")
    return save_svg(source_path, labels[x - 1], labels[y - 1], pairs)


def save_svg(source_path, xlabel, ylabel, pairs):
    xs, ys = zip(*pairs)
    x_min, x_max = min(xs), max(xs)
    y_min, y_max = min(ys), max(ys)
    x_scale = x_max - x_min or 1
    y_scale = y_max - y_min or 1
    stride = math.ceil(len(pairs) / 12000)
    visible = pairs[::stride]
    if visible[-1] != pairs[-1]:
        visible.append(pairs[-1])
    points = " ".join(f"{95 + 790 * ((x - x_min) / x_scale):.2f},{430 - 345 * ((y - y_min) / y_scale):.2f}"
                      for x, y in visible)
    ticks = []
    for index in range(6):
        fraction = index / 5
        x_pos, y_pos = 95 + 790 * fraction, 430 - 345 * fraction
        ticks.extend([
            f'<path d="M{x_pos:.1f} 85V430M95 {y_pos:.1f}H885" stroke="#ddd"/>',
            f'<text x="{x_pos:.1f}" y="451" text-anchor="middle">{x_min + fraction * (x_max - x_min):.5g}</text>',
            f'<text x="88" y="{y_pos + 5:.1f}" text-anchor="end">{y_min + fraction * (y_max - y_min):.5g}</text>',
        ])
    with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8",
                                     prefix=f"circuitos_{source_path.stem}_", suffix=".svg", delete=False) as svg:
        svg.write(f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 950 530">
<rect width="950" height="530" fill="white"/>
<title>{escape(str(source_path))}</title>
<g font-family="sans-serif" fill="#18263b" font-size="14">
<text x="95" y="30" font-size="18">{escape(source_path.name)}</text>
<text x="95" y="54">{len(pairs)} pares válidos · {len(visible)} dibujados en orden de fila</text>
{"".join(ticks)}
<polyline points="{points}" stroke="#176ab7" stroke-width="1.7" fill="none"/>
<text x="490" y="485" text-anchor="middle">{escape(xlabel)}</text>
<text transform="translate(24,257) rotate(-90)" text-anchor="middle">{escape(ylabel)}</text>
</g>
</svg>
''')
        return Path(svg.name)


def plot_table(source_path, menu, open_desktop):
    path = generate_svg(source_path, menu)
    if path is not None:
        print(f"Vista generada desde datos guardados\n{path}")
        open_desktop(path)
