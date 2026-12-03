"""Build the two hierarchical Xschem sheets and their symbols."""
from pathlib import Path

DESIGN = Path(__file__).resolve().parents[1] / 'diseno'
HEADER = 'v {xschem version=3.4.8RC file_version=1.3}\nG {}\nK {}\nV {}\nS {}\nF {}\nE {}\n'
PIN_LAYOUT = {'inver': [(-190,-130), (0,-270), (0,10), (230,-130)]}
INTERFACES = {
    'AND2_COMPACT': (('A','B'), ('Z',)),
    'PREDEC_AB': (('A','B'), ('P0','P1','P2','P3')),
    'DEC38': (('A','B','C'), tuple(f'Y{i}' for i in range(8))),
}


def make_symbol(name, inputs, outputs):
    half_height = max(len(inputs), len(outputs))*20
    pins = []
    shapes = [f'B 4 -110 {-half_height} 110 {half_height} {{}}',
              f'T {{{name}}} -53 -11 0 0 0.2 0.2 {{}}',
              f'T {{@name}} 30 {-half_height-24} 0 0 0.19 0.19 {{}}']
    for group, side, direction in ((inputs,-1,'in'),(outputs,1,'out')):
        for index,pin in enumerate(group):
            y = (2*index + 1 - len(group))*20
            x = side*150
            pins.append((pin, x, y, direction))
            shapes.append(f'L 4 {min(x,side*110)} {y} {max(x,side*110)} {y} {{}}')
            shapes.append(f'T {{{pin}}} {-104 if side < 0 else 79} {y-10} 0 0 0.18 0.18 {{}}')
    for pin, side in [('VDD',-1),('GND',1)]:
        y = side*(half_height+30)
        pins.append((pin,0,y,'in' if name=='AND2_COMPACT' else 'inout'))
        shapes.append(f'L 4 0 {min(y,side*half_height)} 0 {max(y,side*half_height)} {{}}')
    for pin,x,y,direction in pins:
        shapes.append(f'B 5 {x-3} {y-3} {x+3} {y+3} {{name={pin} dir={direction}}}')
    keys = 'K {type=subcircuit\nformat="@name @pinlist @symname"\ntemplate="name=x1"}'
    (DESIGN/f'{name}.sym').write_text(HEADER.replace('K {}', keys)+'\n'.join(shapes)+'\n')
    PIN_LAYOUT[name] = [(x,y) for _,x,y,_ in pins]


def make_sheet(name, view, notes, insts):
    lines = [f'T {{{view}}} 0 -110 0 0 0.6 0.6 {{}}',
             f'T {{{notes}}} 0 -50 0 0 0.32 0.32 {{}}']
    inputs, outputs = INTERFACES[name]
    port_groups = ((inputs,'ipin',0), (outputs,'opin',200), (('VDD','GND'),'iopin',380))
    i = 0
    for pins,sym,y0 in port_groups:
        start_x = 0
        for p in pins:
            i += 1
            lines.append(f'C {{{sym}.sym}} {start_x} {y0} 0 0 {{name=p{i} lab={p}}}')
            start_x += 120
    label_count = 0
    for cell, inst, x, y, nodes in insts:
        lines.append(f'C {{{cell}.sym}} {x} {y} 0 0 {{name={inst}}}')
        assert len(PIN_LAYOUT[cell]) == len(nodes), inst
        for (dx,dy),node in zip(PIN_LAYOUT[cell],nodes):
            px,py = x+dx,y+dy
            wx = px-45 if dx<0 else px+45 if dx>0 else px
            wy = py-35 if dx==0 and dy<0 else py+35 if dx==0 else py
            lines.append(f'N {min(px,wx)} {min(py,wy)} {max(px,wx)} {max(py,wy)} {{lab={node}}}')
            label_count += 1
            lines.append(f'C {{lab_pin.sym}} {wx} {wy} 0 {int(dx>0)} {{name=l{label_count} lab={node}}}')
    (DESIGN/f'{name}.sch').write_text(HEADER+'\n'.join(lines)+'\n')


if __name__ == '__main__':
    for name, (ins, outs) in INTERFACES.items():
        make_symbol(name, ins, outs)
    pre = [('inver','x_inv_a',240,790,('A','VDD','GND','AN')),
           ('inver','x_inv_b',240,1160,('B','VDD','GND','BN'))]
    for i in range(4):
        pre.append(('AND2_COMPACT',f'x_p{i}',(710,1200)[i%2],(660,1000)[i//2],
                    ('A' if i&2 else 'AN','B' if i&1 else 'BN',f'P{i}','VDD','GND')))
    make_sheet('PREDEC_AB','Predecodificador A B','P0, P1, P2, P3 representan AB = 00, 01, 10, 11.',pre)
    top = [('PREDEC_AB','x_ab',260,650,('A','B','P0','P1','P2','P3','VDD','GND')),
           ('inver','x_inv_c',235,1120,('C','VDD','GND','CN'))]
    for i in range(8):
        top.append(('AND2_COMPACT',f'x_y{i}',(795,1300)[i%2],(600,820,1040,1260)[i//2],
                    (f'P{i//2}','C' if i%2 else 'CN',f'Y{i}','VDD','GND')))
    make_sheet('DEC38','Decodificador 3 a 8','ABC selecciona Y[4 A + 2 B + C]. Salidas activas en alto.',top)
