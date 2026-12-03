"""Generate the hierarchical RCA4, its symbol, and an interactive Xschem bench."""
from pathlib import Path

from banco import A, B, CARRIES, INPUTS, XSCHEM_BATCH, LOAD_FF, MODELS, OUTPUTS, PORTS, SUM, controls, pwl, schedule, vectors

DESIGN = Path(__file__).resolve().parents[1] / 'diseno'
HEADER = 'v {xschem version=3.4.8RC file_version=1.3}\nG {}\nK {}\nV {}\nS {}\nF {}\nE {}\n'
FA_COORDS = ((-140,-40),(-140,0),(-140,40),(140,-25),(140,25),(0,-95),(0,95))
RCA_COORDS = (*((-160, -160 + 40 * i) for i in range(9)),
              *((160, -80 + 40 * i) for i in range(5)), (0,-220), (0,220))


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


def symbol():
    props = 'K {type=subcircuit\nformat="@name @pinlist @symname"\ntemplate="name=x1"}'
    shapes = ['B 4 -120 -190 120 190 {}','T {RCA4} -36 -18 0 0 0.31 0.31 {}',
              'T {@name} 30 -207 0 0 0.19 0.19 {}']
    for pin, (x,y) in zip(PORTS, RCA_COORDS):
        if x:
            edge = -120 if x < 0 else 120
            shapes.append(f'L 4 {min(x,edge)} {y} {max(x,edge)} {y} {{}}')
            shapes.append(f'T {{{pin}}} {(-113 if x < 0 else 65)} {y-10} 0 0 0.19 0.19 {{}}')
        else:
            edge = -190 if y < 0 else 190
            shapes.append(f'L 4 0 {min(y,edge)} 0 {max(y,edge)} {{}}')
            shapes.append(f'T {{{pin}}} 6 {y-10} 0 0 0.19 0.19 {{}}')
        direction = 'in' if pin in INPUTS else 'out' if pin in OUTPUTS else 'inout'
        shapes.append(f'B 5 {x-3} {y-3} {x+3} {y+3} {{name={pin} dir={direction}}}')
    (DESIGN/'RCA4.sym').write_text(HEADER.replace('K {}', props)+'\n'.join(shapes)+'\n')


def design():
    sheet = Sheet('Sumador de cuatro bits SKY130A', 'FA0 (LSB) a FA3 (MSB)')
    for i,pin in enumerate(PORTS):
        sym = 'ipin' if pin in INPUTS else 'opin' if pin in OUTPUTS else 'iopin'
        sheet.component(sym, 110*(i%8), 0 if i < 8 else 75, f'name=p{i+1} lab={pin}')
    for i in range(4):
        x, y = 300+485*i, 360
        in_net, out_net = ('Cin',*CARRIES)[i], (*CARRIES,'Cout')[i]
        sheet.block('FULL_ADDER', f'xFA{i}', x, y, FA_COORDS,
                    (A[i], B[i], in_net if i==0 else None, SUM[i],
                     out_net if i==3 else None, 'VDD', 'GND'))
        if i < 3:
            next_x = x+485-140
            mid_x = (x+140+next_x)//2
            sheet.wire(x+140,y+25,mid_x,y+25,out_net,False)
            sheet.wire(mid_x,y+25,mid_x,y+40,out_net,False)
            sheet.wire(next_x,y+40,mid_x,y+40,out_net)
    sheet.write('RCA4')


def testbench():
    rows, waves, stop = schedule(batch=XSCHEM_BATCH)
    sheet = Sheet('Banco transitorio del RCA4', f'TT, 1.8 V, 27 °C, 10 fF por salida externa. {len(rows)} transiciones del lote {XSCHEM_BATCH:02d}.')
    sheet.block('RCA4','xDUT',600,410,RCA_COORDS,(*INPUTS,*OUTPUTS,'VDD','0'))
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
                          *controls(stop,'TB_RCA4_tran.tsv',vectors(INPUTS,OUTPUTS,CARRIES))])
    sheet.component('code',950,405,f'name=SIM only_toplevel=true value="{command}"')
    sheet.write('TB_RCA4')


if __name__ == '__main__':
    symbol()
    design()
    testbench()
