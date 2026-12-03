"""Genera esquemáticos y símbolos Xschem de ambas arquitecturas."""
from pathlib import Path

from bench_dff import FUNCTIONAL, STOP, controls, pwl

DESIGN = Path(__file__).resolve().parents[1] / "diseno"
HEADER = "v {xschem version=3.4.8RC file_version=1.3}\nG {}\nK {}\nV {}\nS {}\nF {}\nE {}\n"
PORTS = ("D", "CLK", "Q", "Qbar", "VDD", "GND")
PINS6 = ((-120,-20),(-120,20),(120,-20),(120,20),(0,-100),(0,100))
PINS5 = ((-120,-20),(-120,20),(120,0),(0,-100),(0,100))
AND = ((-150,-20),(-150,20),(150,0),(0,-70),(0,70))
INV = ((-120,0),(0,-100),(0,100),(120,0))


class Sheet:
    def __init__(self, title):
        self.lines = [f"T {{{title}}} 0 -145 0 0 0.48 0.48 {{}}"]
        self.index = 0

    def component(self, sym, x, y, props):
        self.lines.append(f"C {{{sym}.sym}} {x} {y} 0 0 {{{props}}}")

    def pin(self, x, y, net, flip=0):
        self.index += 1
        self.component("lab_pin", x, y, f"name=l{self.index} lab={net}")
        if flip:
            self.lines[-1] = self.lines[-1].replace(" 0 0 {", " 0 1 {")

    def block(self, sym, name, x, y, coords, nets):
        assert len(coords) == len(nets)
        self.component(sym, x, y, f"name=x{name}")
        for (px, py), net in zip(coords, nets):
            ax, ay = x+px, y+py
            bx = ax + (50 if px > 0 else -50 if px < 0 else 0)
            by = ay + (40 if px == 0 and py > 0 else -40 if px == 0 else 0)
            self.lines.append(f"N {min(ax,bx)} {min(ay,by)} {max(ax,bx)} {max(ay,by)} {{lab={net}}}")
            self.pin(bx, by, net, px > 0)

    def declare(self, ports):
        for i, net in enumerate(ports, 1):
            sym = "iopin" if net in ("VDD", "GND") else "opin" if net in ("Q","Qbar") else "ipin"
            self.component(sym, 130*i-110, -60, f"name=p{i} lab={net}")

    def note(self, x, y, text):
        self.lines.append(f"T {{{text}}} {x} {y} 0 0 0.28 0.28 {{}}")

    def write(self, name):
        (DESIGN / f"{name}.sch").write_text(HEADER + "\n".join(self.lines) + "\n")


def symbol(name, label, second, clock=False):
    source = (DESIGN / "LATCH_SR.sym").read_text()
    source = source.replace("Latch SR", label).replace("{S}", "{D}").replace("name=S ", "name=D ")
    source = source.replace("{R}", "{" + second + "}").replace("name=R ", f"name={second} ")
    if clock:
        source = source.replace("T {CLK} -72 10", "T {CLK} -54 10")
        source += "L 4 -80 12 -68 20 {}\nL 4 -80 28 -68 20 {}\n"
    (DESIGN / f"{name}.sym").write_text(source)


def generate():
    symbol("LATCH_D", "Latch D", "EN")
    symbol("DFF_MS", "Flip-Flop D", "CLK", True)
    latch = Sheet("Latch D activo en HIGH")
    latch.declare(("D","EN","Q","Qbar","VDD","GND"))
    latch.note(20,60,"S = EN AND D     R = EN AND NOT(D)")
    latch.block("inver","NotD",220,470,INV,("D","VDD","GND","DB"))
    latch.block("AND2_COMPACT","GateS",710,230,AND,("D","EN","S","VDD","GND"))
    latch.block("AND2_COMPACT","GateR",710,470,AND,("DB","EN","R","VDD","GND"))
    latch.block("LATCH_SR","SR",1210,345,PINS6,("S","R","Q","Qbar","VDD","GND"))
    latch.write("LATCH_D")
    for direct in (False, True):
        title = "Flip-Flop D maestro-esclavo por flanco ascendente"
        sheet = Sheet(title)
        sheet.declare(PORTS)
        if direct:
            sheet.note(20,45,"Variante de comparación con EN_M = NOT(CLK) y EN_S = CLK")
            sheet.block("inver","Clock1",220,235,INV,("CLK","VDD","GND","EN_M"))
            en_s = "CLK"
        else:
            sheet.note(20,45,"Dos fases sin solape mediante CLK y una réplica retardada DLY6.")
            for i in range(1, 7):
                sheet.block("inver",f"Clock{i}",220+430*((i-1)%3),230+340*((i-1)//3),INV,
                            ("CLK" if i==1 else f"DLY{i-1}","VDD","GND",f"DLY{i}"))
            sheet.block("NOR2_COMPACT","EnableM",220,925,PINS5,("CLK","DLY6","EN_M","VDD","GND"))
            sheet.block("AND2_COMPACT","EnableS",650,925,AND,("CLK","DLY6","EN_S","VDD","GND"))
            en_s = "EN_S"
        sheet.note(20,1115,"Maestro transparente durante fase baja")
        sheet.note(530,1115,"Esclavo transparente durante fase alta")
        sheet.block("LATCH_D","Master",220,1320,PINS6,("D","EN_M","QM","QMB","VDD","GND"))
        sheet.block("LATCH_D","Slave",730,1320,PINS6,("QM",en_s,"Q","Qbar","VDD","GND"))
        sheet.write("DFF_DIRECT" if direct else "DFF_MS")

    bench = Sheet("Banco funcional del Flip-Flop D")
    bench.block("DFF_MS","DUT",700,290,PINS6,("D","CLK","Q","Qbar","VDD","0"))
    for i,(net,value) in enumerate((
        ("D",pwl(*FUNCTIONAL["d"])),("CLK",pwl(*FUNCTIONAL["clk"])),("VDD","1.8")
    )):
        y = 40+i*120
        bench.component("vsource",130,y,f'name=V{net} value="{value}" hide_texts=true')
        bench.pin(130,y-30,net)
        bench.component("gnd",130,y+30,f"name=g{i} lab=0")
    for i,net in enumerate(("Q","Qbar")):
        x = 970 + i*190
        bench.component("capa",x,250,f"name=C{net} value=10f m=1")
        bench.pin(x,220,net)
        bench.component("gnd",x,280,f"name=gc{i} lab=0")
    bench.component("code_shown",10,470,
                    'name=SIM only_toplevel=true value="' + controls(STOP, ("d","clk","q","qbar")) + '"')
    bench.write("TB_DFF_MS")


if __name__ == "__main__":
    generate()
