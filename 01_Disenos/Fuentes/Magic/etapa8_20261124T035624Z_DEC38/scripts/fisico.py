"""Compose the decoder from verified leaves using M2 columns and M3 tracks.

All coordinates are Magic internal units (0.005 µm). INV already has M2
accesses from the verified Stage 7 copy. AND2 receives only access geometry.
"""
from pathlib import Path
from shutil import copyfile

SOURCE = Path(__file__).resolve().parents[1]/'layout_fuente'
INV = {'input':(295,-13),'out':(117,240),'VDD':(-55,419),'GND':(-248,88)}
PRE_PORTS = dict(zip(('A','B','P0','P1','P2','P3','VDD','GND'),
                     ((-2250+220*i,2260) for i in range(8))))
DEC_PORTS = dict(zip(('A','B','C',*(f'Y{i}' for i in range(8)),'VDD','GND'),
                     ((-5200+200*i,5440) for i in range(13))))


class Magic:
    def __init__(self):
        self.cmd = ['drc off']

    def box(self, rect):
        self.cmd.append('box values '+' '.join(f'{v}i' for v in rect))

    def wire(self, layer, start, end, width):
        (x1,y1),(x2,y2) = start,end
        assert x1==x2 or y1==y2
        h = width//2
        self.box((min(x1,x2)-h,min(y1,y2)-h,max(x1,x2)+h,max(y1,y2)+h))
        self.cmd.append(f'paint {layer}')

    def pad(self, layer, xy, width):
        self.wire(layer,xy,xy,width)

    def port_labels(self, ports):
        for i,(name,(x,y)) in enumerate(ports.items(),1):
            self.box((x-24,y-24,x+24,y+24))
            self.cmd.extend((f'label {name} center metal2',f'port make {i}'))

    def and_access(self, source, column, local=False):
        x,y = source
        if local:
            self.wire('locali',(x,y),(column,y),44)
            self.pad('viali',(column,y),34)
            x = column
        self.wire('metal1',(x,y),(column,y),68)
        self.pad('via1',(column,y),52)
        self.wire('metal2',(column,y-44),(column,y+100),60)
        return column,y+100

    def make_and(self):
        cell = 'AND2_COMPACT.mag'
        src = (SOURCE/cell).read_text().split('<< labels >>')[0]
        Path(cell).write_text(src+'<< end >>\n')
        self.cmd.append('load AND2_COMPACT')
        ports = {
            'A':self.and_access((73,-58),73),
            'B':self.and_access((169,-58),169),
            'Z':self.and_access((356,136),430,local=True),
            'VDD':self.and_access((24,245),-65),
            'GND':self.and_access((-88,42),-220),
        }
        self.port_labels(ports)
        self.cmd.append('save')
        return ports

    def route(self, top, ports, first_track, instances):
        self.cmd.append(f'load {top}')
        nets = {name:[xy] for name,xy in ports.items()}
        for cell,name,dx,pins,mapping in instances:
            self.cmd.extend((f'getcell {cell} child 0i 0i parent {dx}i 0i',
                             f'identify {name}','select clear'))
            assert pins.keys()==mapping.keys(), name
            for pin,(x,y) in pins.items():
                nets.setdefault(mapping[pin],[]).append((x+dx,y))
        for i,(net, connections) in enumerate(nets.items()):
            assert len(connections)>=2, (top,net)
            track = first_track+160*i
            xs = [x for x,_ in connections]
            self.wire('metal3',(min(xs),track),(max(xs),track),96 if net in ('VDD','GND') else 72)
            for x,y in connections:
                self.wire('metal2',(x,min(y,track-44)),(x,max(y,track+44)),60)
                self.pad('via2',(x,track),56)
        self.port_labels(ports)
        self.cmd.append('save')


def inverter(name, x, input_net, output_net):
    return 'INV',name,x,INV,dict(input=input_net,out=output_net,VDD='VDD',GND='GND')


def and_gate(name, x, pins, a, b, z):
    return 'AND2_COMPACT',name,x,pins,dict(A=a,B=b,Z=z,VDD='VDD',GND='GND')


def generate():
    copyfile(SOURCE/'INV.mag','INV.mag')
    magic = Magic()
    and_pins = magic.make_and()
    pre = [inverter('x_inv_a',0,'A','AN'),inverter('x_inv_b',720,'B','BN')]
    for i in range(4):
        pre.append(and_gate(f'x_p{i}',1500+840*i,and_pins,'A' if i&2 else 'AN',
                            'B' if i&1 else 'BN',f'P{i}'))
    magic.route('PREDEC_AB',PRE_PORTS,590,pre)
    decoder = [('PREDEC_AB','x_ab',0,PRE_PORTS,dict(zip(PRE_PORTS,PRE_PORTS))),
               inverter('x_inv_c',5400,'C','CN')]
    for i in range(8):
        decoder.append(and_gate(f'x_y{i}',6380+840*i,and_pins,f'P{i//2}','C' if i&1 else 'CN',f'Y{i}'))
    magic.route('DEC38',DEC_PORTS,2470,decoder)
    magic.cmd.append('quit -noprompt')
    Path('generar.tcl').write_text('\n'.join(magic.cmd)+'\n')


if __name__=='__main__':
    generate()
