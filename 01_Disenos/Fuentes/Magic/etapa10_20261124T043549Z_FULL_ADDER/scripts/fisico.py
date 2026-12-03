"""Place two verified Half Adders and route a copy of OR2 in Magic."""
from pathlib import Path
from shutil import copyfile

SOURCE=Path(__file__).resolve().parents[1]/'layout_fuente'
HA_PORTS=dict(zip(('A','B','S','C','VDD','GND'),((-1820+230*i,2590) for i in range(6))))
HA2=(22100,0)
ORIGIN_OR=(9500,2730)
TOP_PORTS=dict(zip(('A','B','Cin','S','Cout','VDD','GND'),
                   ((x,5340) for x in (-2800,-2570,19740,19900,10880,4500,4830))))


class Layout:
    def __init__(self):
        self.tcl=['drc off']

    def box(self,coords):
        self.tcl.append('box values '+' '.join(f'{v}i' for v in coords))

    def wire(self,layer,start,end,width):
        (x1,y1),(x2,y2)=start,end
        assert x1==x2 or y1==y2
        h=width//2
        self.box((min(x1,x2)-h,min(y1,y2)-h,max(x1,x2)+h,max(y1,y2)+h))
        self.tcl.append(f'paint {layer}')

    def pad(self,layer,center,width):
        self.wire(layer,center,center,width)

    def or_access(self,start,m1_x,m3_x,local=False):
        x,y=start
        if local:
            self.wire('locali',(x,y),(m1_x,y),44)
            self.pad('viali',(m1_x,y),34)
            x=m1_x
        self.wire('metal1',(x,y),(m1_x,y),68)
        self.pad('via1',(m1_x,y),52)
        lo,hi=sorted((m1_x,m3_x))
        self.wire('metal2',(lo-44,y),(hi+44,y),60)
        self.pad('via2',(m3_x,y),56)
        self.wire('metal3',(m3_x,y-46),(m3_x,y+108),72)
        return m3_x,y+108

    def or_layout(self):
        self.tcl.append('load OR2')
        ports={
            'A':self.or_access((73,-58),-92,-212),
            'B':self.or_access((169,-58),169,277),
            'Y':self.or_access((717,140),852,960,local=True),
            'VDD':self.or_access((325,339),325,115),
            'GND':self.or_access((390,42),390,480),
        }
        self.tcl.append('save')
        return ports

    def make_top(self,or_ports):
        self.tcl.append('load FULL_ADDER')
        nets={name:[p] for name,p in TOP_PORTS.items()}
        parts=[
            ('HALF_ADDER','x_ha1',(0,0),HA_PORTS,dict(zip(HA_PORTS,('A','B','S1','C1','VDD','GND')))),
            ('HALF_ADDER','x_ha2',HA2,HA_PORTS,dict(zip(HA_PORTS,('S1','Cin','S','C2','VDD','GND')))),
            ('OR2','x_or',ORIGIN_OR,or_ports,dict(zip(or_ports,('C1','C2','Cout','VDD','GND')))),
        ]
        for cell,name,(dx,dy),ports,net_of in parts:
            self.tcl.extend((f'getcell {cell} child 0i 0i parent {dx}i {dy}i',f'identify {name}','select clear'))
            for p,(x,y) in ports.items():
                nets.setdefault(net_of[p],[]).append((x+dx,y+dy))
        for i,(name,points) in enumerate(nets.items()):
            assert len(points)>=2
            y=3440+180*i
            lo=min(x for x,_ in points)
            hi=max(x for x,_ in points)
            self.wire('metal4',(lo,y),(hi,y),96 if name in ('VDD','GND') else 72)
            for x,yy in points:
                self.wire('metal3',(x,min(yy,y-44)),(x,max(yy,y+44)),72)
                self.pad('via3',(x,y),64)
            if name not in TOP_PORTS:
                x=(lo+hi)//2
                self.box((x-20,y-20,x+20,y+20))
                self.tcl.append(f'label {name} center metal4')
        for i,(name,(x,y)) in enumerate(TOP_PORTS.items(),1):
            self.box((x-25,y-25,x+25,y+25))
            self.tcl.extend((f'label {name} center metal3',f'port make {i}'))
        self.tcl.extend(('save','quit -noprompt'))


if __name__=='__main__':
    for cell in ('HALF_ADDER','XOR2_CMOS','AND2_COMPACT','OR2'):
        copyfile(SOURCE/f'{cell}.mag',f'{cell}.mag')
    layout=Layout()
    pins=layout.or_layout()
    layout.make_top(pins)
    Path('generar.tcl').write_text('\n'.join(layout.tcl)+'\n')
