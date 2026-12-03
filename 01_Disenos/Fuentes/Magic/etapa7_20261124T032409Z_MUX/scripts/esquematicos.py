"""Generate Xschem sheets and symbols for the two MUX cells."""
from pathlib import Path

design = Path(__file__).resolve().parents[1] / 'diseno'
header = 'v {xschem version=3.4.8RC file_version=1.3}\nG {}\nK {}\nV {}\nS {}\nF {}\nE {}\n'
mux_interfaces = {
    'MUX2': ['D0', 'D1', 'S', 'Y', 'VDD', 'GND'],
    'MUX4': ['D0', 'D1', 'D2', 'D3', 'S0', 'S1', 'Y', 'VDD', 'GND'],
}
pin_geometry = {
    'inver': [(-190, -130), (0, -270), (0, 10), (230, -130)],
    'NAND': [(-430, -330), (-430, -250), (-260, -470), (-260, -80), (-20, -290)],
}


def symbol(name, pins):
    inputs = pins[:pins.index('Y')]
    mid = (len(inputs) - 1) * 20
    right = mid
    bottom = 2 * mid + 20
    shape = [
        'L 4 -80 -20 -80 ' + str(bottom) + ' {}',
        'L 4 -80 -20 70 10 {}',
        f'L 4 -80 {bottom} 70 {bottom - 30} {{}}',
        f'L 4 70 10 70 {bottom - 30} {{}}',
        'L 4 0 -50 0 0 {}',
        f'L 4 0 {bottom - 20} 0 {bottom + 30} {{}}',
        f'L 4 70 {right} 110 {right} {{}}',
        f'T {{{name}:1}} -18 {mid-18} 0 0 0.27 0.27 {{}}',
        'T {@name} 75 -18 0 0 0.22 0.22 {}',
    ]
    coords = []
    for i, p in enumerate(inputs):
        y = 40 * i
        coords.append((-120, y))
        shape.extend([f'L 4 -120 {y} -80 {y} {{}}', f'T {{{p}}} -72 {y-9} 0 0 0.2 0.2 {{}}'])
    coords.extend([(110, right), (0, -50), (0, bottom + 30)])
    for p, (x, y) in zip(pins, coords):
        direction = 'out' if p == 'Y' else 'inout' if p in {'VDD', 'GND'} else 'in'
        shape.append(f'B 5 {x-3} {y-3} {x+3} {y+3} {{name={p} dir={direction}}}')
    shape.extend([f'T {{VDD}} 4 -14 0 0 0.16 0.16 {{}}', f'T {{GND}} 4 {bottom-30} 0 0 0.16 0.16 {{}}'])
    properties = 'K {type=subcircuit\nformat="@name @pinlist @symname"\ntemplate="name=x1"}'
    (design / f'{name}.sym').write_text(header.replace('K {}', properties) + '\n'.join(shape) + '\n')
    pin_geometry[name] = coords


def sheet(name, title, notes, blocks):
    lines = [f'T {{{title}}} -140 -135 0 0 0.55 0.55 {{}}',
             f'T {{{notes}}} -140 -82 0 0 0.31 0.31 {{}}']
    for i, pin in enumerate(mux_interfaces[name], 1):
        sym = 'opin' if pin == 'Y' else 'iopin' if pin in {'VDD', 'GND'} else 'ipin'
        lines.append(f'C {{{sym}.sym}} -70 {80 + 45*i} 0 0 {{name=p{i} lab={pin}}}')
    label_id = 0
    for cell, instance, (x, y), nodes in blocks:
        lines.append(f'C {{{cell}.sym}} {x} {y} 0 0 {{name={instance}}}')
        for (dx, dy), node in zip(pin_geometry[cell], nodes):
            px, py = x + dx, y + dy
            wx = px + (-45 if dx < 0 else 45 if dx > 0 else 0)
            wy = py + (-30 if dx == 0 and dy < -30 else 30 if dx == 0 else 0)
            lines.append(f'N {min(px,wx)} {min(py,wy)} {max(px,wx)} {max(py,wy)} {{lab={node}}}')
            label_id += 1
            lines.append(f'C {{lab_pin.sym}} {wx} {wy} 0 {int(dx > 0)} {{name=l{label_id} lab={node}}}')
    (design / f'{name}.sch').write_text(header + '\n'.join(lines) + '\n')


if __name__ == '__main__':
    for name, ports in mux_interfaces.items():
        symbol(name, ports)
    sheet('MUX2', 'MUX2:1 · selección por S',
          'Y = D0 cuando S=0 y D1 cuando S=1. Conexiones por etiquetas.',
          [('inver', 'x_inv', (380, 420), ['S', 'VDD', 'GND', 'SN']),
           ('NAND', 'x_lo', (1250, 515), ['D0', 'SN', 'VDD', 'GND', 'N0']),
           ('NAND', 'x_hi', (1250, 1100), ['D1', 'S', 'VDD', 'GND', 'N1']),
           ('NAND', 'x_y', (1900, 750), ['N0', 'N1', 'VDD', 'GND', 'Y'])])
    sheet('MUX4', 'MUX4:1 · árbol de tres MUX2:1',
          'S0 selecciona cada par. S1 selecciona la salida de los pares.',
          [('MUX2', 'x_01', (390, 160), ['D0', 'D1', 'S0', 'Y01', 'VDD', 'GND']),
           ('MUX2', 'x_23', (390, 460), ['D2', 'D3', 'S0', 'Y23', 'VDD', 'GND']),
           ('MUX2', 'x_y', (850, 310), ['Y01', 'Y23', 'S1', 'Y', 'VDD', 'GND'])])
