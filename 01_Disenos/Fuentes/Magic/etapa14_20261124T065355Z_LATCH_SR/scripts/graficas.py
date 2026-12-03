"""Traza SVG de tensión frente al tiempo a partir de las muestras originales."""
from pathlib import Path
from bisect import bisect_left, bisect_right
import math
import sys

run = Path(sys.argv[1])
colors = ("#237a65", "#ab511c", "#0059ae", "#9d3576")


def load(mode):
    with (run / mode / "ondas.tsv").open() as stream:
        next(stream)
        rows = [tuple(map(float, row.split())) for row in stream]
    return [row[0] * 1e9 for row in rows], rows


models = {mode: load(mode) for mode in ("pre", "post")}


def reduce(points, tolerance):
    """Conserva desviaciones verticales visibles incluidos pulsos breves."""
    kept = {0, len(points) - 1}
    stack = [(0, len(points) - 1)]
    while stack:
        left, right = stack.pop()
        x0, y0 = points[left]
        x1, y1 = points[right]
        slope = (y1 - y0) / (x1 - x0)
        distance, pivot = max(
            ((abs(y - (y0 + slope * (x - x0))), index)
             for index in range(left + 1, right)
             for x, y in (points[index],)), default=(0, left))
        if distance > tolerance:
            kept.add(pivot)
            stack.extend([(left, pivot), (pivot, right)])
    return [points[index] for index in sorted(kept)]


def plot(filename, title, begin, end, interval):
    width, height = 1200, 690
    left, right = 98, 1150
    chart_height = 123
    svg = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}">',
           f'<rect width="{width}" height="{height}" fill="#fff"/>',
           '<g font-family="DejaVu Sans, sans-serif" fill="#172238">',
           f'<text x="{left}" y="36" font-size="24" font-weight="bold">{title}</text>']

    def x(time):
        return left + (time - begin) / (end - begin) * (right - left)

    def y(voltage, top):
        return top + chart_height * (1.86 - voltage) / 1.92

    def text(tx, ty, content, size=12, anchor="start", color="#172238"):
        svg.append(f'<text x="{tx:.2f}" y="{ty:.2f}" font-size="{size}" text-anchor="{anchor}" fill="{color}">{content}</text>')

    def line(xa, ya, xb, yb, color="#dfe5ed", options=""):
        svg.append(f'<line x1="{xa:.2f}" y1="{ya:.2f}" x2="{xb:.2f}" y2="{yb:.2f}" stroke="{color}" {options}/>')

    for index, (label, mode, traces) in enumerate([
        ("Entradas comunes", "pre", ((1, "S"), (2, "R"))),
        ("Salidas pre-layout", "pre", ((3, "Q"), (4, "Qbar"))),
        ("Salidas post-layout RC", "post", ((3, "Q"), (4, "Qbar"))),
    ]):
        top = 79 + 181 * index
        text(left, top - 12, label, 16)
        text(42, top + 60, "V", 14, "middle")
        svg.append(f'<rect x="{left}" y="{top}" width="{right-left}" height="{chart_height}" fill="#f7f9fc"/>')
        for step in range(math.ceil(begin / interval), math.floor(end / interval) + 1):
            t = step * interval
            line(x(t), top, x(t), top + chart_height)
            if index == 2:
                text(x(t), top + chart_height + 23, f"{t:g}", 12, "middle")
        for value in (0, .54, .9, 1.26, 1.8):
            line(left, y(value, top), right, y(value, top),
                 "#b5c0ce" if value in (.54, 1.26) and index else "#dfe5ed",
                 'stroke-dasharray="4 4"' if value in (.54, 1.26) else "")
            text(left - 10, y(value, top) + 4, f"{value:g}", 12, "end")
        time, rows = models[mode]
        first, last = bisect_left(time, begin), bisect_right(time, end)
        for rank, (col, node) in enumerate(traces):
            color = colors[col - 1]
            path = reduce([(time[i], rows[i][col]) for i in range(first, last)], .001)
            coordinates = " ".join(f"{x(t):.2f},{y(v, top):.2f}" for t, v in path)
            # R y Qbar discontinuas para que se distingan cuando las trazas coinciden.
            dash = 'stroke-dasharray="5 3"' if rank else ""
            svg.append(f'<polyline fill="none" stroke="{color}" stroke-width="2" {dash} points="{coordinates}"/>')
            label_x = right - 145 + rank * 78
            line(label_x, top-17, label_x + 21, top-17, color, f'stroke-width="2" {dash}')
            text(label_x + 26, top-13, node, 12, color=color)
    text((left + right)/2, 634, "Tiempo (ns)", 15, "middle")
    text(left, 667, "SKY130A TT · 1.8 V · 27 °C · 10 fF por salida", 13)
    svg.append("</g></svg>")
    (run / filename).write_text("\n".join(svg) + "\n")


plot("transitorio.svg", "Latch SR · secuencia completa", 0, 2550, 250)
plot("retardo_set.svg", "Latch SR · SET después de HOLD con Q=0", 1019.8, 1021.2, .2)
plot("retardo_reset.svg", "Latch SR · RESET después de HOLD con Q=1", 2029.8, 2031.2, .2)
plot("liberacion.svg", "Latch SR · liberación simultánea del estado prohibido", 2369.8, 2374, .5)
plot("arranque.svg", "Latch SR · arranque con S=R=0 y primer RESET", 0, 22, 2)
