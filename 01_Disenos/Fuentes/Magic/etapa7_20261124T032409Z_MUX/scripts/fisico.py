"""Generate Magic edits on copies of the verified INV and NAND2 layouts.

Coordinates use the 0.005 µm internal grid. M2 columns connect to M3 tracks
through via2. Port landings above the tracks allow the next level to overlap
M2 directly. M1 jogs keep the inverter pin columns separate.
"""
from pathlib import Path

GRID_M2 = 60
GRID_M3 = 72
MUX2_PORTS = dict(zip(('D0', 'D1', 'S', 'Y', 'VDD', 'GND'),
                      ((-2150 + 180*i, 2490) for i in range(6))))
MUX4_PORTS = dict(zip(('D0', 'D1', 'D2', 'D3', 'S0', 'S1', 'Y', 'VDD', 'GND'),
                      ((-3920 + 190*i, 4600) for i in range(9))))
ORIGINALS = Path(__file__).resolve().parents[1] / 'layout'


class Magic:
    def __init__(self):
        self.commands = ['drc off']

    def write(self, command):
        self.commands.append(command)

    def box(self, *rect):
        self.write('box values ' + ' '.join(f'{v}i' for v in rect))

    def paint(self, layer, *rect):
        self.box(*rect)
        self.write(f'paint {layer}')

    def pad(self, layer, x, y, width):
        half = width//2
        self.paint(layer, x-half, y-half, x+half, y+half)

    def wire(self, layer, start, end, width):
        (x1, y1), (x2, y2) = start, end
        assert x1 == x2 or y1 == y2
        h = width//2
        self.paint(layer, min(x1,x2)-h, min(y1,y2)-h, max(x1,x2)+h, max(y1,y2)+h)

    def ports(self, pins):
        for i, (name, (x, y)) in enumerate(pins.items(), 1):
            self.box(x-24,y-24,x+24,y+24)
            self.write(f'label {name} center metal2')
            self.write(f'port make {i}')

    def use(self, name, instance, x, y=0):
        self.write(f'getcell {name} child 0i 0i parent {x}i {y}i')
        self.write(f'identify {instance}')
        self.write('select clear')

    def access(self, point, column, local_interconnect):
        x, y = point
        if local_interconnect:
            self.pad('locali', x, y, 44)
            self.pad('viali', x, y, 34)
        self.wire('metal1', point, (column, y), 72)
        self.pad('via1', column, y, 52)
        self.wire('metal2', (column, y-44), (column, y+100), GRID_M2)
        return column, y+100

    def route(self, children, nets, ports, first_track):
        for cell, instance, x in children:
            self.use(cell,instance,x)
        for i, (net, points) in enumerate(nets.items()):
            track = first_track + 160*i
            anchors = list(points)
            if net in ports:
                anchors.append(ports[net])
            left, right = min(x for x,y in anchors), max(x for x,y in anchors)
            self.wire('metal3', (left,track), (right,track), GRID_M3)
            for x, y in anchors:
                self.wire('metal2', (x,min(y,track-44)), (x,max(y,track+44)), GRID_M2)
                self.pad('via2', x, track, 56)
        self.ports(ports)
        self.write('save')


def copy_without_labels(name):
    src = (ORIGINALS / f'{name}.mag').read_text()
    Path(f'{name}.mag').write_text(src.split('<< labels >>')[0] + '<< end >>\n')


def generate():
    magic = Magic()
    copy_without_labels('INV')
    magic.write('load INV')
    inv = {
        'input': magic.access((73,-113), 295, False),
        'out': magic.access((117,140), 117, True),
        'VDD': magic.access((29,319), -55, True),
        'GND': magic.access((29,-12), -248, True),
    }
    magic.ports(inv)
    magic.write('save')

    copy_without_labels('NAND2')
    magic.write('load NAND2')
    nand = {
        'A': magic.access((148,230), 148, False),
        'B': magic.access((1428,230), 1428, False),
        'Z': magic.access((840,70), 840, True),
        'VDD': magic.access((640,730), 640, True),
        'GND': magic.access((1050,-910), 1050, True),
    }
    magic.ports(nand)
    magic.write('save')

    def pin(pins, name, dx):
        x, y = pins[name]
        return x + dx, y

    inv_x, low_x, high_x, final_x = -830, 0, 1870, 3740
    i = lambda name: pin(inv,name,inv_x)
    low = lambda name: pin(nand,name,low_x)
    high = lambda name: pin(nand,name,high_x)
    final = lambda name: pin(nand,name,final_x)
    magic.write('load MUX2')
    magic.route(
        [('INV','x_inv',inv_x), ('NAND2','x_lo',low_x), ('NAND2','x_hi',high_x), ('NAND2','x_y',final_x)],
        {'D0': [low('A')], 'D1': [high('A')], 'S': [i('input'),high('B')],
         'SN': [i('out'),low('B')], 'N0': [low('Z'),final('A')], 'N1': [high('Z'),final('B')],
         'Y': [final('Z')], 'VDD': [i('VDD'),low('VDD'),high('VDD'),final('VDD')],
         'GND': [i('GND'),low('GND'),high('GND'),final('GND')]},
        MUX2_PORTS, 970,
    )
    second, output = 7600, 15200
    lo = lambda name: pin(MUX2_PORTS,name,0)
    hi = lambda name: pin(MUX2_PORTS,name,second)
    y = lambda name: pin(MUX2_PORTS,name,output)
    magic.write('load MUX4')
    magic.route(
        [('MUX2','x_01',0), ('MUX2','x_23',second), ('MUX2','x_y',output)],
        {'D0': [lo('D0')], 'D1': [lo('D1')], 'D2': [hi('D0')], 'D3': [hi('D1')],
         'S0': [lo('S'),hi('S')], 'S1': [y('S')], 'Y01': [lo('Y'),y('D0')],
         'Y23': [hi('Y'),y('D1')], 'Y': [y('Y')],
         'VDD': [lo('VDD'),hi('VDD'),y('VDD')], 'GND': [lo('GND'),hi('GND'),y('GND')]},
        MUX4_PORTS, 2680,
    )
    magic.write('quit -noprompt')
    Path('generar.tcl').write_text('\n'.join(magic.commands) + '\n')


if __name__ == '__main__':
    generate()
