"""Utilidades de dibujo Xschem derivadas del generador de la Etapa 16."""
from pathlib import Path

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
            sym = "iopin" if net in ("VDD", "GND") else "opin" if net.startswith("Q") else "ipin"
            self.component(sym, 130*i-110, -60, f"name=p{i} lab={net}")

    def note(self, x, y, text):
        self.lines.append(f"T {{{text}}} {x} {y} 0 0 0.28 0.28 {{}}")

    def write(self, name):
        (DESIGN / f"{name}.sch").write_text(HEADER + "\n".join(self.lines) + "\n")

