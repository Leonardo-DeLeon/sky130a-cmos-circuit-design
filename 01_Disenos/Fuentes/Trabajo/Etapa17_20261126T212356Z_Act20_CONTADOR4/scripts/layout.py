"""Coloca cuatro JK intactos y enruta reloj, excitación y alimentación."""
from collections import defaultdict
from pathlib import Path
from shutil import copyfile

from layout_dff import Layout
from topology import JK_PINS, PORTS, TOP, stages

ROOT = Path(__file__).resolve().parents[1]
PITCH = 11200
JK_X = (-8000,-7800,-1200,-1000,-800,-600,-400)
ESCAPE = {
    "J": (-9400, 7260),
    "K": (-9600, 7388),
    "CLK": (-8750, 7516),
    "Q": (-9800, 7644),
    "VDD": (-10000, 7772),
    "GND": (-10200, 7900),
}
GLOBAL = dict(VDD=-18100, GND=-17260, RST=-18900, NRST=-19700,
              Q0=-20500, Q1=-21300, Q2=-22100, T2=-22900)
GATE_PINS = {
    "INV": ("input","VDD","GND","out"),
    "AND2_COMPACT": ("A","B","Z","VDD","GND"),
    "OR2": ("A","B","Y","VDD","GND"),
}


class CounterLayout(Layout):
    def __init__(self):
        super().__init__()
        self.base_y = 0
        self.trunks = defaultdict(list)

    def instance(self, cell, name, x):
        self.commands.extend((
            f"getcell {cell} child 0i 0i parent {x}i {self.base_y}i",
            f"identify {name}", "select clear",
        ))

    def device_box(self, coords):
        x0,y0,x1,y1 = coords
        super().box((x0,y0+self.base_y,x1,y1+self.base_y))

    def access_gate(self, cell, name, dx):
        # Emplea los accesos verificados de DFF y JK a las mismas geometrías.
        self.box = self.device_box
        try:
            if cell != "OR2":
                pins = super().access(cell, name, dx)
            else:
                self.instance(cell, name, dx)
                pins = {}
                rows = (("A",73,-58,-92,-212),("B",169,-58,169,277),
                        ("Y",717,140,852,960),("VDD",325,339,325,115),
                        ("GND",390,42,390,480))
                for pin, x, y, m1, m3 in rows:
                    if pin == "Y":
                        self.wire("locali",(x+dx,y),(m1+dx,y),18)
                        self.pad("viali",(m1+dx,y),17)
                        x = m1
                    self.wire("metal1",(x+dx,y),(m1+dx,y),34)
                    self.pad("via1",(m1+dx,y),26)
                    self.wire("metal2",(m1+dx,y),(m3+dx,y),34)
                    self.via2(m3+dx,y)
                    pins[pin] = (m3+dx,y+100)
        finally:
            del self.box
        return {pin:(x,y+self.base_y) for pin,(x,y) in pins.items()}

    def join34(self, x, y):
        self.wire("metal3",(x,y-48),(x,y+48),36)
        self.pad("via3",(x,y),32)

    def port_label(self, net, point, layer):
        x,y = point
        self.box((x-20,y-20,x+20,y+20))
        self.commands.extend((f"label {net} center {layer}",f"port make {PORTS.index(net)+1}"))
        qualifying = (("inout","power") if net == "VDD" else
                      ("inout","ground") if net == "GND" else
                      ("output","signal") if net.startswith("Q") else
                      ("input","signal"))
        self.commands.extend((f"port class {qualifying[0]}", f"port use {qualifying[1]}"))

    def escape(self, bit, nets, jk):
        offset = bit*PITCH
        self.base_y = offset
        self.instance("JK_FF",f"Bit{bit}",0)
        for pin, net, x in zip(JK_PINS, jk, JK_X):
            if pin == "Qbar":
                continue
            a, channel_y = ESCAPE[pin]
            y = channel_y+offset
            self.wire("metal3",(x,7675+offset),(x,y),36)
            self.join34(x,y)
            self.wire("metal4",(a,y),(x,y),33)
            self.join34(a,y)
            if pin == "CLK":
                self.trunks["CLK"].append(y)
            else:
                nets[net].append((a,y))

    def route_row(self, bit, gates, jk):
        offset = bit*PITCH
        nets = defaultdict(list)
        self.escape(bit,nets,jk)
        self.base_y = offset+5500
        for index, (cell,name,connections) in enumerate(gates):
            points = self.access_gate(cell,name,-16100+index*1750)
            for pin, net in zip(GATE_PINS[cell],connections):
                nets[net].append(points[pin])
        assert len({x for points in nets.values() for x,y in points}) == sum(map(len,nets.values()))
        for index,(net,points) in enumerate(nets.items()):
            y = offset+8400+330*index
            xs = [x for x,_ in points]
            if net in GLOBAL:
                trunk = GLOBAL[net]
                xs.append(trunk)
                self.pad("metal4",(trunk,y),123)
                self.pad("via4",(trunk,y),118)
                self.trunks[net].append(y)
            self.wire("metal4",(min(xs),y),(max(xs),y),58 if net in ("VDD","GND") else 38)
            for x, yy in points:
                self.wire("metal3",(x,yy),(x,y),36)
                self.join34(x,y)
            if net == "Q3":
                self.wire("metal4",(xs[0]-150,y),(xs[0],y),38)
                self.port_label(net,(xs[0],y),"metal4")
            elif net not in PORTS:
                self.label((max(xs)-105,y),net,layer="metal4")

    def draw_trunks(self):
        x,_ = ESCAPE["CLK"]
        ys = self.trunks["CLK"]
        self.wire("metal3",(x,min(ys)),(x,max(ys)),82)
        self.port_label("CLK",(x,round((min(ys)+max(ys))/2)),"metal3")
        for net, x in GLOBAL.items():
            ys = self.trunks[net]
            self.wire("metal5",(x,min(ys)-130),(x,max(ys)+130),
                      210 if net in ("VDD","GND") else 170)
            if net in PORTS:
                self.port_label(net,(x,ys[0] if net.startswith("Q")
                                    else round((min(ys)+max(ys))/2)),"metal5")


def generate():
    for child in (ROOT/"layout_fuente").glob("*.mag"):
        copyfile(child,child.name)
    layout = CounterLayout()
    layout.commands.append(f"load {TOP}")
    for bit,gates,jk in stages():
        layout.route_row(bit,gates,jk)
    layout.draw_trunks()
    layout.commands.extend(("save","quit -noprompt"))
    Path("generar.tcl").write_text("\n".join(layout.commands)+"\n")


if __name__ == "__main__":
    generate()
