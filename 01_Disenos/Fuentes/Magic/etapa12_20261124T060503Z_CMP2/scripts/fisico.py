"""Connect verified SKY130A gates with parent-level access and M3/M4 tracks."""
from collections import defaultdict
from pathlib import Path
from shutil import copyfile

from banco import PORTS
from esquematicos import CMP1_PORTS

SOURCE = Path(__file__).resolve().parents[1] / 'layout_fuente'
LEAVES = ('INV','AND2_COMPACT','OR2','XNOR2')
PIN1 = {pin:(-2660+240*i,4200) for i,pin in enumerate(CMP1_PORTS)}
PIN2 = {pin:(-5050+240*i,9360) for i,pin in enumerate(PORTS)}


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
        elif cell=='INV':
            from_lower('input',73,-113,73,73)
            from_lower('out',117,140,327,394,True)
            from_lower('VDD',29,319,-168,-168,True)
            from_lower('GND',-99,42,-99,-364,True)
        elif cell=='XNOR2':
            for pin,x,y in (('A',230,-600),('B',1830,-1140)):
                self.pad('metal2',(x+dx,y),68)
                self.via2(x+dx,y)
                points[pin]=(x+dx,y+100)
            points['B']=self.bridge(dx+1830,-1060,-450)
            points['GND']=self.bridge(dx+3900,-1500,-450)
            points['VDD']=(dx+70,-780)
            from_lower('Y',25817,-2147,26560,26680,True)
        else:
            assert cell=='CMP1',cell
            points={pin:(x+dx,y) for pin,(x,y) in PIN1.items()}
        return points

    def via2(self,x,y):
        self.pad('metal2',(x,y),80)
        self.wire('metal3',(x,y-44),(x,y+100),72)
        self.pad('via2',(x,y),56)

    def bridge(self,x,y1,y2):
        for y in (y1,y2):
            self.wire('metal3',(x,y-44),(x,y+44),80)
            self.pad('via3',(x,y),64)
        self.wire('metal4',(x,y1),(x,y2),108)
        return x,y2+44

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
            width=160 if net in ('VDD','GND') else 92
            self.wire('metal4',(min(xs),y),(max(xs),y),width)
            for x,yy in points:
                self.wire('metal3',(x,min(yy,y-44)),(x,max(yy,y+44)),72)
                self.pad('via3',(x,y),64)
            if net in labels:
                self.label('metal4',((xs[0]+xs[1])//2,y),net)
        for i,name in enumerate(ports,1):
            self.label('metal3',pins[name],name,i)
        self.commands.append('save')


def gate(name,identity,x,a,b,y):
    return name,identity,x,{'A':a,'B':b,('Z' if name=='AND2_COMPACT' else 'Y'):y,
                           'VDD':'VDD','GND':'GND'}


def cmp1(identity,x,a,b,gt,eq,lt):
    p=dict(zip(CMP1_PORTS,(a,b,gt,eq,lt,'VDD','GND')))
    return 'CMP1',identity,x,p


def inv(identity,x,a,out):
    return 'INV',identity,x,{'input':a,'out':out,'VDD':'VDD','GND':'GND'}


def build():
    for leaf in LEAVES:
        copyfile(SOURCE/f'{leaf}.mag',f'{leaf}.mag')
    layout=Layout()
    layout.build_cell('CMP1',CMP1_PORTS,PIN1,[
        gate('XNOR2','xEQ',0,'A','B','EQ'),
        inv('xIA',28400,'A','nA'),
        inv('xIB',30700,'B','nB'),
        gate('AND2_COMPACT','xGT',33000,'A','nB','GT'),
        gate('AND2_COMPACT','xLT',35500,'nA','B','LT'),
    ],1800,())
    layout.build_cell('CMP2',PORTS,PIN2,[
        cmp1('xMSB',0,'A1','B1','G1','E1','L1'),
        cmp1('xLSB',40600,'A0','B0','G0','E0','L0'),
        gate('AND2_COMPACT','xPG',80400,'E1','G0','PG'),
        gate('AND2_COMPACT','xEQ',82800,'E1','E0','EQ'),
        gate('AND2_COMPACT','xPL',85200,'E1','L0','PL'),
        gate('OR2','xGT',87600,'G1','PG','GT'),
        gate('OR2','xLT',90200,'L1','PL','LT'),
    ],5000,('E1','E0'))
    layout.commands.append('quit -noprompt')
    Path('generar.tcl').write_text('\n'.join(layout.commands)+'\n')


if __name__=='__main__':
    build()
