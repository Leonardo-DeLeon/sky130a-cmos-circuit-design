"""Integra el DFF y las compuertas sin editar sus celdas Magic."""
import sys
from pathlib import Path
from shutil import copyfile

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT/"referencias"))
from layout_dff import Layout, EXT_PINS, gate, inv
from bench import PORTS


class JKLayout(Layout):
    def __init__(self):
        super().__init__()
        self.dy = 0

    def box(self, coords):
        x0,y0,x1,y1 = coords
        super().box((x0,y0+self.dy,x1,y1+self.dy))

    def instance(self, cell, name, x):
        self.commands.extend((f"getcell {cell} child 0i 0i parent {x}i {self.dy}i",
                              f"identify {name}","select clear"))

    def access(self, cell, instance, dx):
        if cell == "DFF_MS":
            self.instance(cell,instance,dx)
            return {pin:(x+dx,y) for pin,(x,y) in EXT_PINS.items()}
        self.dy = 6350
        if cell == "OR2":
            self.instance(cell,instance,dx)
            points = {}
            # Accesos reproducidos de CMP4 a la misma geometría OR2.
            for pin,x,y,m1,m3 in (("A",73,-58,-92,-212),("B",169,-58,169,277),
                                   ("Y",717,140,852,960),("VDD",325,339,325,115),
                                   ("GND",390,42,390,480)):
                if pin == "Y":
                    self.wire("locali",(x+dx,y),(m1+dx,y),18)
                    self.pad("viali",(m1+dx,y),17)
                    x = m1
                self.wire("metal1",(x+dx,y),(m1+dx,y),34)
                self.pad("via1",(m1+dx,y),26)
                self.wire("metal2",(m1+dx,y),(m3+dx,y),34)
                self.via2(m3+dx,y)
                points[pin] = (m3+dx,y+100)
        else:
            points = super().access(cell,instance,dx)
        points = {pin:(x,y+self.dy) for pin,(x,y) in points.items()}
        self.dy = 0
        return points


def generate():
    for child in (ROOT/"layout_fuente").glob("*.mag"):
        copyfile(child, child.name)
    layout = JKLayout()
    pins = dict(zip(PORTS, ((x,7675) for x in
                (-8000,-7800,-1200,-1000,-800,-600,-400))))
    layout.build("JK_FF", pins, (
        inv("NotK",-7300,"K","KB"),
        gate("AND2_COMPACT","SetTerm",-6000,"J","Qbar","J_Qbar"),
        gate("AND2_COMPACT","HoldTerm",-4650,"KB","Q","KB_Q"),
        ("OR2","Next",-3300,dict(A="J_Qbar",B="KB_Q",Y="D_JK",VDD="VDD",GND="GND")),
        ("DFF_MS","State",0,dict(D="D_JK",CLK="CLK",Q="Q",Qbar="Qbar",VDD="VDD",GND="GND")),
    ), 8050)
    layout.commands.append("quit -noprompt")
    Path("generar.tcl").write_text("\n".join(layout.commands)+"\n")


if __name__ == "__main__":
    generate()
