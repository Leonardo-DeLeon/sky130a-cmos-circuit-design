"""Create the Half Adder symbol, hierarchical sheet, and Xschem testbench."""
from pathlib import Path

from banco import INPUTS, MODELS, OUTPUTS, PORTS, prep_stimuli, pwl, tran_control

DESIGN = Path(__file__).resolve().parents[1]/'diseno'
HEADER = 'v {xschem version=3.4.8RC file_version=1.3}\nG {}\nK {}\nV {}\nS {}\nF {}\nE {}\n'
FULL_COORDS = [(-140,-40),(-140,0),(-140,40),(140,-25),(140,25),(0,-95),(0,95)]
SYMBOL_PINS = {
    'FULL_ADDER': FULL_COORDS,
    'HALF_ADDER': [(-140,-30),(-140,30),(140,-30),(140,30),(0,-95),(0,95)],
    'OR2': [(-120,-20),(-120,20),(120,0),(0,-100),(0,100)],
}


class Sheet:
    def __init__(self, title, note):
        self.contents = [f'T {{{title}}} 0 -200 0 0 0.52 0.52 {{}}',
                         f'T {{{note}}} 0 -140 0 0 0.30 0.30 {{}}']
        self.label_id = 0

    def component(self, sym,x,y,props):
        self.contents.append(f'C {{{sym}.sym}} {x} {y} 0 0 {{{props}}}')

    def labeled_wire(self,x,y,dx,dy,net):
        tx,ty = x+dx,y+dy
        self.contents.append(f'N {min(x,tx)} {min(y,ty)} {max(x,tx)} {max(y,ty)} {{lab={net}}}')
        self.label_id += 1
        flip = int(dx>0)
        self.contents.append(f'C {{lab_pin.sym}} {tx} {ty} 0 {flip} {{name=l{self.label_id} lab={net}}}')

    def block(self,sym,name,x,y,nets):
        pins = SYMBOL_PINS[sym]
        assert len(pins)==len(nets)
        self.component(sym,x,y,f'name={name}')
        for (px,py),net in zip(pins,nets):
            dx = 50 if px>0 else -50 if px<0 else 0
            dy = 32 if not px and py>0 else -32 if not px and py<0 else 0
            self.labeled_wire(x+px,y+py,dx,dy,net)

    def to_file(self,name):
        (DESIGN/f'{name}.sch').write_text(HEADER+'\n'.join(self.contents)+'\n')


def symbol():
    props = 'K {type=subcircuit\nformat="@name @pinlist @symname"\ntemplate="name=x1"}'
    shapes = ['B 4 -100 -65 100 65 {}','T {FULL ADDER} -52 -8 0 0 0.24 0.24 {}',
              'T {@name} 50 -85 0 0 0.19 0.19 {}']
    for port,(x,y) in zip(PORTS,FULL_COORDS):
        if x:
            xx = 100 if x>0 else -100
            shapes.append(f'L 4 {min(x,xx)} {y} {max(x,xx)} {y} {{}}')
            shapes.append(f'T {{{port}}} {60 if x>0 else -95} {y-10} 0 0 0.20 0.20 {{}}')
        else:
            yy = 65 if y>0 else -65
            shapes.append(f'L 4 0 {min(y,yy)} 0 {max(y,yy)} {{}}')
        direction = 'in' if port in INPUTS else 'out' if port in OUTPUTS else 'inout'
        shapes.append(f'B 5 {x-3} {y-3} {x+3} {y+3} {{name={port} dir={direction}}}')
    (DESIGN/'FULL_ADDER.sym').write_text(HEADER.replace('K {}',props)+'\n'.join(shapes)+'\n')


def design():
    s = Sheet('Sumador completo SKY130A','HA1 genera S1 y C1. HA2 suma Cin a S1. OR2 combina C1 y C2.')
    for i,p in enumerate(PORTS,1):
        sym = 'ipin' if p in INPUTS else 'opin' if p in OUTPUTS else 'iopin'
        s.component(sym,110*(i-1),0,f'name=p{i} lab={p}')
    s.block('HALF_ADDER','x_ha1',300,255,('A','B','S1','C1','VDD','GND'))
    s.block('HALF_ADDER','x_ha2',815,255,('S1','Cin','S','C2','VDD','GND'))
    s.block('OR2','x_or',815,660,('C1','C2','Cout','VDD','GND'))
    s.to_file('FULL_ADDER')


def testbench():
    sheet = Sheet('Banco independiente · Sumador completo',
                  'TT · 1.8 V · 27 °C · 10 fF por salida · 88 transiciones')
    sheet.block('FULL_ADDER','xDUT',510,250,(*INPUTS,*OUTPUTS,'VDD','0'))
    _,waves,stop = prep_stimuli()
    sources = [(f'V{p}',p,pwl(w)) for p,w in zip(INPUTS,waves)]+[('VVDD','VDD','1.8')]
    for i,(name,net,value) in enumerate(sources):
        y = 120+130*i
        sheet.component('vsource',70,y,f'name={name} value="{value}" hide_texts=true')
        sheet.labeled_wire(70,y-30,-42,0,net)
        sheet.component('gnd',70,y+30,f'name=g{i} lab=0')
    for i,net in enumerate(OUTPUTS):
        x = 920+175*i
        sheet.component('capa',x,250,f'name=CL{net} m=1 value=10f')
        sheet.labeled_wire(x,220,-42,0,net)
        sheet.component('gnd',x,280,f'name=gc{i} lab=0')
    command = '\n'.join([f'.lib {MODELS} tt','.temp 27',*tran_control(stop,'TB_FULL_ADDER_tran.tsv')])
    sheet.component('code',920,405,f'name=SIM only_toplevel=true value="{command}"')
    sheet.to_file('TB_FULL_ADDER')


if __name__=='__main__':
    symbol()
    design()
    testbench()
