"""Route RCA4 above four unchanged FULL_ADDER instances in Magic."""
from pathlib import Path
from shutil import copyfile

from banco import A, B, CARRIES, PORTS, SUM

SOURCE = Path(__file__).resolve().parents[1] / 'layout_fuente'
PITCH = 46000
LAYER_ACCESS = 5340
PORT_ACCESS = 5530
PINS = {'A': -2800, 'B': -2570, 'Cin': 19740, 'S': 19900, 'Cout': 10880,
        'VDD': 4500, 'GND': 4830}
CELLS = ('AND2_COMPACT', 'XOR2_CMOS', 'HALF_ADDER', 'OR2', 'FULL_ADDER')


class Layout:
    def __init__(self):
        self.tcl = ['drc off', 'load RCA4']

    def box(self, coords):
        self.tcl.append('box values ' + ' '.join(f'{v}i' for v in coords))

    def wire(self, layer, start, end, width):
        (x1, y1), (x2, y2) = start, end
        assert x1 == x2 or y1 == y2
        h = width//2
        self.box((min(x1,x2)-h, min(y1,y2)-h, max(x1,x2)+h, max(y1,y2)+h))
        self.tcl.append(f'paint {layer}')

    def label(self, layer, x, y, name, port=None):
        self.box((x-25, y-25, x+25, y+25))
        self.tcl.append(f'label {name} center {layer}')
        if port is not None:
            self.tcl.append(f'port make {port}')

    def track(self, xs, y, width, column_width):
        self.wire('metal4', (min(xs),y), (max(xs),y), width)
        for x in xs:
            self.wire('metal3', (x,LAYER_ACCESS), (x,y+44), column_width)
            self.wire('via3', (x,y), (x,y), 64)


def build():
    for cell in CELLS:
        copyfile(SOURCE/f'{cell}.mag', f'{cell}.mag')
    layout = Layout()
    port_x = {'Cin': PINS['Cin'], 'Cout': 3*PITCH+PINS['Cout']}
    for i in range(4):
        x = i*PITCH
        layout.tcl.extend((f'getcell FULL_ADDER child 0i 0i parent {x}i 0i',
                           f'identify xFA{i}', 'select clear'))
        for pin, name in (('A', A[i]), ('B', B[i]), ('S', SUM[i])):
            port_x[name] = x+PINS[pin]
    for i, net in enumerate(CARRIES):
        begin, end = i*PITCH+PINS['Cout'], (i+1)*PITCH+PINS['Cin']
        y = 5790+240*i
        layout.track([begin,end], y, 112, 72)
        layout.label('metal4', end, y, net)
    for rail, y in (('VDD',6620),('GND',7070)):
        xs = [i*PITCH+PINS[rail] for i in range(4)]
        layout.track(xs, y, 320, 120)
        port_x[rail] = xs[0]
    assert set(port_x) == set(PORTS)
    for i, net in enumerate(PORTS, 1):
        x = port_x[net]
        layout.wire('metal3', (x,LAYER_ACCESS), (x,PORT_ACCESS), 72)
        layout.label('metal3', x, PORT_ACCESS, net, i)
    layout.tcl.extend(['save', 'quit -noprompt'])
    Path('generar.tcl').write_text('\n'.join(layout.tcl) + '\n')


if __name__ == '__main__':
    build()
