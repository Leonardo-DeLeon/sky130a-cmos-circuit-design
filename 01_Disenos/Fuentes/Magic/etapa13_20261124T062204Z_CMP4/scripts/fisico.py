"""Connect verified SKY130A gates with parent-level access and M3/M4 tracks."""
from collections import defaultdict
from pathlib import Path
from shutil import copyfile
import re

from banco import INTERNALS, PORTS
from esquematicos import CMP2_PORTS

SOURCE = Path(__file__).resolve().parents[1] / 'layout_fuente'
LEAVES = ('INV','AND2_COMPACT','OR2','XNOR2','CMP1','CMP2')
L_X = 110500
PG_X, EQ_X, PL_X, GT_X, LT_X = 92500, 94900, 97300, 99600, 102100
PORT_Y = 16100


def child_ports():
    layout=(SOURCE/'CMP2.mag').read_text()
    assert 'magscale 1 2' in layout
    labels=re.findall(r'^rlabel metal3 (-?\d+) (-?\d+) (-?\d+) (-?\d+) \d+ (\w+)\nport ',layout,re.M)
    pins={name:((int(x)+int(xx))//2,(int(y)+int(yy))//2)
          for x,y,xx,yy,name in labels}
    assert set(pins)==set(CMP2_PORTS),pins
    return pins


CHILD_PINS = child_ports()


def external_ports():
    positions = {}
    for nets,dx in ((('A3','A2','B3','B2'),0),(('A1','A0','B1','B0'),L_X)):
        for pin,net in zip(CMP2_PORTS,nets):
            positions[net]=(CHILD_PINS[pin][0]+dx,PORT_Y)
    for name,x in (('GT',GT_X+960),('EQ',EQ_X+610),('LT',LT_X+960)):
        positions[name]=(x,PORT_Y)
    for rail in ('VDD','GND'):
        positions[rail]=(CHILD_PINS[rail][0],PORT_Y)
    return {p:positions[p] for p in PORTS}


class Layout:
    def __init__(self):
        self.commands = ['drc off']

    def box(self, coords):
        self.commands.append('box values '+' '.join(f'{v}i' for v in coords))

    def wire(self, layer, start, end, width):
        (x,y),(xx,yy) = start,end
        assert x==xx or y==yy
        half=width//2
        self.box((min(x,xx)-half,min(y,yy)-half,max(x,xx)+half,max(y,yy)+half))
        self.commands.append(f'paint {layer}')

    def pad(self, layer, point, width):
        self.wire(layer,point,point,width)

    def instance(self, cell, name, x, y=0):
        self.commands.extend((f'getcell {cell} child 0i 0i parent {x}i {y}i',
                              f'identify {name}','select clear'))

    def routable(self, cell, name, dx):
        self.instance(cell,name,dx)
        points={}
        def from_lower(pin,x,y,m1,m3,local=False):
            if local:
                self.wire('locali',(x+dx,y),(m1+dx,y),36)
                self.pad('viali',(m1+dx,y),34)
                x=m1
            self.wire('metal1',(x+dx,y),(m1+dx,y),68)
            self.pad('via1',(m1+dx,y),52)
            self.wire('metal2',(m1+dx,y),(m3+dx,y),68)
            self.via2(m3+dx,y)
            points[pin]=(m3+dx,y+100)
        if cell=='AND2_COMPACT':
            from_lower('A',73,-58,-180,-180)
            from_lower('B',169,-58,169,244)
            from_lower('Z',352,136,551,610,True)
            from_lower('VDD',24,245,24,24)
            from_lower('GND',-88,54,-88,-392)
        elif cell=='OR2':
            from_lower('A',73,-58,-92,-212)
            from_lower('B',169,-58,169,277)
            from_lower('Y',717,140,852,960,True)
            from_lower('VDD',325,339,325,115)
            from_lower('GND',390,42,390,480)
        else:
            assert cell=='CMP2',cell
            points={pin:(x+dx,y) for pin,(x,y) in CHILD_PINS.items()}
        return points

    def via2(self,x,y):
        self.pad('metal2',(x,y),80)
        self.wire('metal3',(x,y-44),(x,y+100),72)
        self.pad('via2',(x,y),56)

    def label(self,layer,point,net,port=None):
        x,y=point
        self.box((x-22,y-22,x+22,y+22))
        self.commands.append(f'label {net} center {layer}')
        if port:
            self.commands.append(f'port make {port}')

    def build_cell(self, cell, ports, pins, parts, track_y, labels):
        self.commands.append(f'load {cell}')
        nets=defaultdict(list,{name:[where] for name,where in pins.items()})
        for gate,name,dx,mapping in parts:
            access=self.routable(gate,name,dx)
            assert set(access)==set(mapping),gate
            for pin,net in mapping.items():
                nets[net].append(access[pin])
        for j,(net,points) in enumerate(nets.items()):
            assert len(points)>=2,net
            y=track_y+240*j
            xs=[p[0] for p in points]
            columns=defaultdict(list)
            for x,yy in points:
                columns[x].append(yy)
            if len(columns)==1:
                x,ys=next(iter(columns.items()))
                self.wire('metal3',(x,min(ys)),(x,max(ys)),72)
                continue
            width=160 if net in ('VDD','GND') else 92
            self.wire('metal4',(min(xs),y),(max(xs),y),width)
            for x,ys in columns.items():
                self.wire('metal3',(x,min(*ys,y-44)),(x,max(*ys,y+44)),72)
                self.pad('via3',(x,y),64)
            if net in labels:
                x=xs[0]+100 if xs[1]>xs[0] else xs[0]-100
                self.label('metal4',(x,y),net)
        for i,name in enumerate(ports,1):
            self.label('metal3',pins[name],name,i)
        self.commands.append('save')


def gate(name,identity,x,a,b,y):
    return name,identity,x,{'A':a,'B':b,('Z' if name=='AND2_COMPACT' else 'Y'):y,
                           'VDD':'VDD','GND':'GND'}


def cmp2(half,x,a,b,c,d):
    outputs=tuple(f'{p}_{half}' for p in ('GT','EQ','LT'))
    mapping=dict(zip(CMP2_PORTS,(a,b,c,d,*outputs,'VDD','GND')))
    return 'CMP2',f'xCMP2_{half}',x,mapping


def build():
    for leaf in LEAVES:
        copyfile(SOURCE/f'{leaf}.mag',f'{leaf}.mag')
    layout=Layout()
    layout.build_cell('CMP4',PORTS,external_ports(),[
        cmp2('H',0,'A3','A2','B3','B2'),
        cmp2('L',L_X,'A1','A0','B1','B0'),
        gate('AND2_COMPACT','xPG',PG_X,'EQ_H','GT_L','PG'),
        gate('AND2_COMPACT','xEQ',EQ_X,'EQ_H','EQ_L','EQ'),
        gate('AND2_COMPACT','xPL',PL_X,'EQ_H','LT_L','PL'),
        gate('OR2','xGT',GT_X,'GT_H','PG','GT'),
        gate('OR2','xLT',LT_X,'LT_H','PL','LT'),
    ],10400,(*INTERNALS,'PG','PL'))
    layout.commands.append('quit -noprompt')
    Path('generar.tcl').write_text('\n'.join(layout.commands)+'\n')


if __name__=='__main__':
    build()
