"""Join the verified leaves with M3 columns and M4 tracks.

Coordinates are in 0.005 µm internal units. The XOR source uses 0.01 µm
file units. Its via2 landings sit on the existing M2 buses, away from via1.
"""
from pathlib import Path
from shutil import copyfile

SOURCES=Path(__file__).resolve().parents[1]/'layout_fuente'
XOR_M2={'A':(330,-600),'B':(3530,-1320),'Y':(10090,-1860),'VDD':(170,-780),'GND':(1770,-1140)}
AND_M2={'A':(73,42),'B':(260,60),'Z':(430,236),'VDD':(-65,345),'GND':(-220,142)}
TOP_PORTS=dict(zip(('A','B','S','C','VDD','GND'),((-1820+230*i,2590) for i in range(6))))


class Layout:
    def __init__(self):
        self.cmd=['drc off']

    def box(self,x0,y0,x1,y1):
        self.cmd.append(f'box values {x0}i {y0}i {x1}i {y1}i')

    def wire(self,layer,start,end,width):
        (a,b),(c,d)=start,end
        assert a==c or b==d
        h=width//2
        self.box(min(a,c)-h,min(b,d)-h,max(a,c)+h,max(b,d)+h)
        self.cmd.append(f'paint {layer}')

    def stub(self,x,y):
        self.wire('metal3',(x,y-44),(x,y+110),72)
        self.wire('via2',(x,y),(x,y),56)
        return x,y+110

    def make_leaf(self,cell,pins):
        copyfile(SOURCES/f'{cell}.mag',f'{cell}.mag')
        self.cmd.append(f'load {cell}')
        if cell=='AND2_COMPACT':
            for pin,(x,y) in pins.items():
                if pin=='B':
                    self.wire('metal2',(169,y),(x+44,y),60)
                else:
                    self.wire('metal2',(x,y-44),(x,y+44),60)
        landings={name:self.stub(*point) for name,point in pins.items()}
        self.cmd.append('save')
        return landings

    def make_top(self,xor,and_,dx):
        self.cmd.extend(('load HALF_ADDER',
                         'getcell XOR2_CMOS child 0i 0i parent 0i 0i','identify x_sum','select clear',
                         f'getcell AND2_COMPACT child 0i 0i parent {dx}i 0i','identify x_carry','select clear'))
        nets={name:[point] for name,point in TOP_PORTS.items()}
        for pins,offset,mapping in [(xor,0,{'Y':'S'}),(and_,dx,{'Z':'C'})]:
            for name,(x,y) in pins.items():
                nets[mapping.get(name,name)].append((x+offset,y))
        for i,(name,connections) in enumerate(nets.items()):
            track=1440+180*i
            xs=[x for x,_ in connections]
            self.wire('metal4',(min(xs),track),(max(xs),track),96 if name in ('VDD','GND') else 72)
            for x,y in connections:
                self.wire('metal3',(x,min(y,track-44)),(x,max(y,track+44)),72)
                self.wire('via3',(x,track),(x,track),64)
        for i,(name,(x,y)) in enumerate(TOP_PORTS.items(),1):
            self.box(x-25,y-25,x+25,y+25)
            self.cmd.extend((f'label {name} center metal3',f'port make {i}'))
        self.cmd.extend(('save','quit -noprompt'))


if __name__=='__main__':
    layout=Layout()
    xor=layout.make_leaf('XOR2_CMOS',XOR_M2)
    and_=layout.make_leaf('AND2_COMPACT',AND_M2)
    layout.make_top(xor,and_,19200)
    Path('generar.tcl').write_text('\n'.join(layout.cmd)+'\n')
