"""Ruteo jerárquico SKY130A sobre cuadrícula de Magic de 5 nm."""
from collections import defaultdict
from pathlib import Path
from shutil import copyfile

PORTS = ("D","CLK","Q","Qbar","VDD","GND")
LATCH_PORTS = ("D","EN","Q","Qbar","VDD","GND")
D_PINS = {pin: (p*200-2350, 3650) for p,pin in enumerate(LATCH_PORTS)}
EXT_PINS = {pin: (p*200-2400, 5600) for p,pin in enumerate(PORTS)}
RAILS = ("VDD","GND")
SOURCE = Path(__file__).resolve().parents[1]/"layout_fuente"


class Layout:
    def __init__(self):
        self.commands = ["drc off"]

    def box(self, coords):
        self.commands.append("box values "+" ".join(f"{n}i" for n in coords))

    def wire(self, layer, start, end, half):
        x,y = start
        xx,yy = end
        assert x == xx or y == yy
        self.box((min(x,xx)-half,min(y,yy)-half,max(x,xx)+half,max(y,yy)+half))
        self.commands.append(f"paint {layer}")

    def pad(self, layer, point, half):
        self.wire(layer,point,point,half)

    def instance(self, cell, name, x):
        self.commands.extend((f"getcell {cell} child 0i 0i parent {x}i 0i",
                              f"identify {name}","select clear"))

    def via2(self, x, y):
        self.pad("metal2",(x,y),40)
        self.wire("metal3",(x,y-44),(x,y+100),36)
        self.pad("via2",(x,y),28)

    def label(self, point, net, port=None, layer="metal4"):
        x,y = point
        self.box((x-20,y-20,x+20,y+20))
        self.commands.append(f"label {net} center {layer}")
        if port is not None:
            self.commands.append(f"port make {port}")
            self.commands.append("port class " + ("inout" if net in RAILS else "output" if net in ("Q","Qbar") else "input"))
            if net in RAILS:
                self.commands.append("port use " + ("power" if net=="VDD" else "ground"))
            else:
                self.commands.append("port use signal")

    def access(self, cell, instance, dx):
        self.instance(cell,instance,dx)
        points = {}

        def lower(pin, x, y, m1, m3, local=False):
            if local:
                if x != m1:
                    self.wire("locali",(x+dx,y),(m1+dx,y),18)
                self.pad("viali",(m1+dx,y),17)
                x = m1
            self.wire("metal1",(x+dx,y),(m1+dx,y),34)
            self.pad("via1",(m1+dx,y),26)
            self.wire("metal2",(m1+dx,y),(m3+dx,y),34)
            self.via2(m3+dx,y)
            points[pin] = (m3+dx,y+100)

        if cell == "INV":
            lower("input",73,-113,-140,-140)
            lower("out",117,140,276,332,True)
            lower("VDD",29,320,29,50,True)
            lower("GND",29,-8,-110,-340,True)
        elif cell == "AND2_COMPACT":
            lower("A",73,-58,-180,-180)
            lower("B",169,-58,169,244)
            lower("Z",352,136,551,610,True)
            lower("VDD",24,245,24,24)
            lower("GND",-88,54,-88,-392)
        elif cell == "NOR2_COMPACT":
            lower("A",73,-62,-180,-180)
            lower("B",169,-62,169,244)
            lower("Z",145,143,300,510,True)
            lower("VDD",-43,214,-43,24,True)
            lower("GND",29,42,29,-400)
        elif cell == "LATCH_SR":
            for pin,x,col in (("S",873,1440),("R",73,-875)):
                self.wire("metal1",(dx+x,-150),(dx+x,-435),34)
                lower(pin,x,-435,x,col)
            for pin,y,col in (("VDD",280,-675),("GND",42,1650)):
                self.wire("metal2",(dx+350,y),(dx+col,y),34)
                self.via2(dx+col,y)
                points[pin]=(dx+col,y+100)
            self.wire("metal3",(dx+600,-250),(dx-450,-250),36)
            points["Qbar"] = (dx-450,-250)
            points["Q"] = (dx+600,420)
        else:
            assert cell == "LATCH_D", cell
            points = {pin:(x+dx,y) for pin,(x,y) in D_PINS.items()}
        return points

    def build(self, cell, pins, devices, band):
        self.commands.append(f"load {cell}")
        nets = defaultdict(list,{port:[point] for port,point in pins.items()})
        for gate,instance,x,mapping in devices:
            access = self.access(gate,instance,x)
            assert set(access) == set(mapping), (instance,access,mapping)
            for pin,net in mapping.items():
                nets[net].append(access[pin])
        columns = [x for points in nets.values() for x,y in points]
        assert len(set(columns))==len(columns),columns
        for index,(net,points) in enumerate(nets.items()):
            y = band+225*index
            if len(points) == 1:
                self.label(points[0],net,layer="metal3")
                continue
            xs = [x for x,yy in points]
            self.wire("metal4",(min(xs),y),(max(xs),y),78 if net in RAILS else 48)
            for x,yy in points:
                self.wire("metal3",(x,min(yy,y-44)),(x,max(yy,y+44)),36)
                self.pad("via3",(x,y),32)
            if net not in pins:
                self.label((min(xs)+80,y),net)
        for index,(pin,position) in enumerate(pins.items(),1):
            self.label(position,pin,index,layer="metal3")
        self.commands.append("save")


def inv(name,x,input_net,output_net):
    return "INV",name,x,dict(input=input_net,out=output_net,VDD="VDD",GND="GND")


def gate(cell,name,x,a,b,z):
    return cell,name,x,dict(A=a,B=b,Z=z,VDD="VDD",GND="GND")


def build():
    for leaf in ("INV","AND2_COMPACT","NOR2_COMPACT","LATCH_SR"):
        copyfile(SOURCE/f"{leaf}.mag",f"{leaf}.mag")
    layout = Layout()
    layout.build("LATCH_D", D_PINS, [
        inv("NotD",0,"D","DB"),
        gate("AND2_COMPACT","GateS",1300,"D","EN","S"),
        gate("AND2_COMPACT","GateR",2600,"DB","EN","R"),
        ("LATCH_SR","SR",4050,dict(S="S",R="R",Q="Q",Qbar="Qbar",VDD="VDD",GND="GND")),
    ], 730)
    clock = [inv(f"Clock{i}",1050*(i-1),"CLK" if i==1 else f"DLY{i-1}",f"DLY{i}") for i in range(1,7)]
    layout.build("DFF_MS", EXT_PINS, [
        *clock,
        gate("NOR2_COMPACT","EnableM",6400,"CLK","DLY6","EN_M"),
        gate("AND2_COMPACT","EnableS",7700,"CLK","DLY6","EN_S"),
        ("LATCH_D","Master",11150,dict(D="D",EN="EN_M",Q="QM",Qbar="QMB",VDD="VDD",GND="GND")),
        ("LATCH_D","Slave",19750,dict(D="QM",EN="EN_S",Q="Q",Qbar="Qbar",VDD="VDD",GND="GND")),
    ], 3950)
    layout.commands.append("quit -noprompt")
    Path("generar.tcl").write_text("\n".join(layout.commands)+"\n")


if __name__ == "__main__":
    build()
