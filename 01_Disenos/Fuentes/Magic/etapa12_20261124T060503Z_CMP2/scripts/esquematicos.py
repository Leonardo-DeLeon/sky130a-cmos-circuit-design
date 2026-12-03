"""Generate the hierarchical CMP2, its symbol, and an interactive Xschem bench."""
from pathlib import Path

from banco import INPUTS, INTERNALS, XSCHEM_BATCH, LOAD_FF, MODELS, OUTPUTS, PORTS, controls, pwl, schedule, vectors

DESIGN = Path(__file__).resolve().parents[1] / 'diseno'
HEADER = 'v {xschem version=3.4.8RC file_version=1.3}\nG {}\nK {}\nV {}\nS {}\nF {}\nE {}\n'
CMP1_PORTS = ('A','B',*OUTPUTS,'VDD','GND')
CMP1_COORDS = ((-160,-30),(-160,30),(160,-60),(160,0),(160,60),(0,-125),(0,125))
CMP2_COORDS = ((-160,-60),(-160,-20),(-160,20),(-160,60),
               (160,-60),(160,0),(160,60),(0,-125),(0,125))
COORDS = {'CMP1':CMP1_COORDS, 'CMP2':CMP2_COORDS,
          'XNOR2':((-50,-30),(-50,30),(50,-100),(50,100),(240,0)),
          'inver':((-120,0),(0,-100),(0,100),(120,0)),
          'AND2_COMPACT':((-150,-20),(-150,20),(150,0),(0,-70),(0,70)),
          'OR2':((-120,-20),(-120,20),(120,0),(0,-100),(0,100))}


class Sheet:
    def __init__(self, title, note):
        self.rows = [f'T {{{title}}} 0 -200 0 0 0.52 0.52 {{}}',
                     f'T {{{note}}} 0 -140 0 0 0.30 0.30 {{}}']
        self.label = 0

    def component(self, sym, x, y, props):
        self.rows.append(f'C {{{sym}.sym}} {x} {y} 0 0 {{{props}}}')

    def wire(self, x, y, tx, ty, net, label=True):
        self.rows.append(f'N {min(x,tx)} {min(y,ty)} {max(x,tx)} {max(y,ty)} {{lab={net}}}')
        if label:
            self.label += 1
            self.rows.append(f'C {{lab_pin.sym}} {tx} {ty} 0 {int(tx>x)} {{name=l{self.label} lab={net}}}')

    def block(self, symbol, name, x, y, coords, nets):
        self.component(symbol, x, y, f'name={name}')
        for (px, py), net in zip(coords, nets):
            if net is None:
                continue
            dx = -50 if px < 0 else 50 if px > 0 else 0
            dy = 0 if px else (-32 if py < 0 else 32)
            self.wire(x+px, y+py, x+px+dx, y+py+dy, net)

    def write(self, name):
        (DESIGN/f'{name}.sch').write_text(HEADER+'\n'.join(self.rows)+'\n')


def symbol(cell, ports, coords):
    props = 'K {type=subcircuit\nformat="@name @pinlist @symname"\ntemplate="name=x1"}'
    shapes = ['B 4 -120 -90 120 90 {}', f'T {{{cell}}} -53 -10 0 0 0.29 0.29 {{}}',
              'T {@name} 54 -109 0 0 0.19 0.19 {}']
    for pin,(x,y) in zip(ports,coords):
        if x:
            edge = -120 if x<0 else 120
            shapes.append(f'L 4 {min(x,edge)} {y} {max(x,edge)} {y} {{}}')
            shapes.append(f'T {{{pin}}} {(-111 if x<0 else 80)} {y-12} 0 0 0.19 0.19 {{}}')
        else:
            edge = -90 if y<0 else 90
            shapes.append(f'L 4 0 {min(y,edge)} 0 {max(y,edge)} {{}}')
            shapes.append(f'T {{{pin}}} 6 {y-10} 0 0 0.19 0.19 {{}}')
        direction = 'inout' if pin in ('VDD','GND') else 'out' if pin in OUTPUTS else 'in'
        shapes.append(f'B 5 {x-3} {y-3} {x+3} {y+3} {{name={pin} dir={direction}}}')
    (DESIGN/f'{cell}.sym').write_text(HEADER.replace('K {}',props)+'\n'.join(shapes)+'\n')


def declare(sheet, ports):
    for i,pin in enumerate(ports):
        sym = 'iopin' if pin in ('VDD','GND') else 'opin' if pin in OUTPUTS else 'ipin'
        sheet.component(sym,110*(i%7),0 if i<7 else 75,f'name=p{i+1} lab={pin}')


def one_bit():
    sheet=Sheet('Comparador de un bit SKY130A','GT = A · !B     EQ = XNOR(A,B)     LT = !A · B')
    declare(sheet,CMP1_PORTS)
    for cell,name,x,y,nets in (
        ('inver','xIA',270,325,('A','VDD','GND','nA')),
        ('inver','xIB',270,700,('B','VDD','GND','nB')),
        ('XNOR2','xEQ',700,520,('A','B','VDD','GND','EQ')),
        ('AND2_COMPACT','xGT',1220,325,('A','nB','GT','VDD','GND')),
        ('AND2_COMPACT','xLT',1220,700,('nA','B','LT','VDD','GND')),
    ):
        sheet.block(cell,name,x,y,COORDS[cell],nets)
    sheet.write('CMP1')


def two_bits():
    sheet=Sheet('Comparador de dos bits SKY130A','El bit 0 contribuye a GT o LT cuando E1 está en HIGH.')
    declare(sheet,PORTS)
    for cell,name,x,y,nets in (
        ('CMP1','xMSB',270,290,('A1','B1','G1','E1','L1','VDD','GND')),
        ('CMP1','xLSB',270,745,('A0','B0','G0','E0','L0','VDD','GND')),
        ('AND2_COMPACT','xPG',760,280,('E1','G0','PG','VDD','GND')),
        ('AND2_COMPACT','xEQ',760,540,('E1','E0','EQ','VDD','GND')),
        ('AND2_COMPACT','xPL',760,800,('E1','L0','PL','VDD','GND')),
        ('OR2','xGT',1220,280,('G1','PG','GT','VDD','GND')),
        ('OR2','xLT',1220,800,('L1','PL','LT','VDD','GND')),
    ):
        sheet.block(cell,name,x,y,COORDS[cell],nets)
    sheet.write('CMP2')


def testbench():
    rows, waves, stop = schedule(batch=XSCHEM_BATCH)
    sheet = Sheet('Banco transitorio del CMP2', f'TT, 1.8 V, 27 °C, 10 fF por salida externa. {len(rows)} transiciones del lote {XSCHEM_BATCH:02d}.')
    sheet.block('CMP2','xDUT',600,410,CMP2_COORDS,(*INPUTS,*OUTPUTS,'VDD','0'))
    sources = [(f'V{p}',p,pwl(w)) for p,w in zip(INPUTS,waves)] + [('VVDD','VDD','1.8')]
    for i,(name,net,value) in enumerate(sources):
        x, y = 75+205*(i//5), 135+120*(i%5)
        sheet.component('vsource',x,y,f'name={name} value="{value}" hide_texts=true')
        sheet.wire(x,y-30,x-42,y-30,net)
        sheet.component('gnd',x,y+30,f'name=g{i} lab=0')
    for i,net in enumerate(OUTPUTS):
        x = 890+150*i
        sheet.component('capa',x,250,f'name=CL{net} m=1 value={LOAD_FF}f')
        sheet.wire(x,220,x-42,220,net)
        sheet.component('gnd',x,280,f'name=gc{i} lab=0')
    command = '\n'.join([f'.lib {MODELS} tt','.temp 27',
                          *controls(stop,'TB_CMP2_tran.tsv',vectors(INPUTS,OUTPUTS,INTERNALS))])
    sheet.component('code',950,405,f'name=SIM only_toplevel=true value="{command}"')
    sheet.write('TB_CMP2')


if __name__ == '__main__':
    symbol('CMP1',CMP1_PORTS,CMP1_COORDS)
    symbol('CMP2',PORTS,CMP2_COORDS)
    one_bit()
    two_bits()
    testbench()
