"""Genera las vistas Xschem a partir del mapa de dispositivos y terminales."""
import os
from pathlib import Path

base = Path(__file__).resolve().parent.parent / "diseno"
top = "OPAMP_2STAGE"
header = "v {xschem version=3.4.8RC file_version=1.2}\nG {}\nK {}\nV {}\nS {}\nE {}\n"
mos = [
    ("M3A", "p", 3, 1, "NX", "NX", "VDD", "VDD"),
    ("M4A", "p", 3, 1, "N1", "NX", "VDD", "VDD"),
    ("M4B", "p", 3, 1, "N1", "NX", "VDD", "VDD"),
    ("M3B", "p", 3, 1, "NX", "NX", "VDD", "VDD"),
    ("M1A", "n", 2, 1, "NX", "VINN", "TAIL", "GND"),
    ("M2A", "n", 2, 1, "N1", "VINP", "TAIL", "GND"),
    ("M2B", "n", 2, 1, "N1", "VINP", "TAIL", "GND"),
    ("M1B", "n", 2, 1, "NX", "VINN", "TAIL", "GND"),
    ("M5", "n", 4, 2, "TAIL", "IREF", "GND", "GND"),
    ("M6", "n", 2, 2, "IREF", "IREF", "GND", "GND"),
    ("M7", "p", 36, 1, "VOUT", "N1", "VDD", "VDD"),
    ("M8", "n", 12, 2, "VOUT", "IREF", "GND", "GND"),
]
positions = [(140, 245), (370, 245), (600, 245), (830, 245),
             (140, 430), (370, 430), (600, 430), (830, 430),
             (370, 620), (140, 620), (1120, 245), (1120, 430)]
ports = [("VINP", "ipin", -140, -30, 0), ("VINN", "ipin", -140, 30, 0),
         ("VOUT", "opin", 140, 0, 0), ("VDD", "iopin", 0, -110, 1),
         ("GND", "iopin", 0, 110, 3), ("IREF", "iopin", -140, 0, 0)]


def label(name, net, x, y, side=0):
    return f"C {{lab_pin.sym}} {x} {y} 0 {side} {{name={name} lab={net}}}"


def text(value, x, y, size=.25):
    return f"T {{{value}}} {x} {y} 0 0 {size} {size} {{}}"


def wire(net, x, y, xx, yy):
    return f"N {x} {y} {xx} {yy} {{lab={net}}}"


def transistor(device, pos):
    name, kind, w, l, drain, gate, source, bulk = device
    x, y = pos
    model = f"{kind}fet_01v8"
    # El PMOS tiene fuente arriba en el símbolo del PDK.
    nets = (source, drain) if kind == "p" else (drain, source)
    result = [f"C {{sky130_fd_pr/{model}.sym}} {x} {y} 0 0 "
              f"{{name={name} W={w} L={l} nf=1 mult=1 ad={w*.5:g} as={w*.5:g} "
              f"pd={2*w+1} ps={2*w+1} nrd={.5/w:.12g} nrs={.5/w:.12g} "
              f"sa=0 sb=0 sd=0 model={model} spiceprefix=X}}"]
    for suffix, net, xx, yy, endx, endy, side in [
        ("U", nets[0], x+20, y-30, x+20, y-65, 1),
        ("L", nets[1], x+20, y+30, x+20, y+65, 1),
        ("G", gate, x-20, y, x-70, y, 0),
        ("B", bulk, x+20, y, x+58, y, 1),
    ]:
        result += [wire(net, xx, yy, endx, endy), label(f"l{name}{suffix}", net, endx, endy, side)]
    return result


def save(name, data, ext="sch"):
    (base / f"{name}.{ext}").write_text(header.rstrip() + "\n" + "\n".join(data) + "\n")


for first in (False, True):
    name = "OPAMP_ETAPA1" if first else top
    connections = list(ports)
    if first:
        connections[2] = ("N1", "opin", 140, 0, 0)
    lines = [text("Par diferencial NMOS con espejo PMOS" if first else
                  "Operacional CMOS de dos etapas | SKY130A", 60, 0, .5),
             text("Espejo PMOS 1:1   ·   M3A M4A M4B M3B", 60, 145, .3),
             text("Par diferencial   ·   M1A M2A M2B M1B", 60, 330, .3),
             text("Referencia de corriente externa aplicada a IREF   ·   Espejo NMOS integrado", 60, 525, .3)]
    for i, (net, symbol, *_rest) in enumerate(connections, 1):
        lines.append(f"C {{{symbol}.sym}} {i*150} 85 0 0 {{name=p{i} lab={net}}}")
    for dev, pos in zip(mos[:10] if first else mos, positions):
        lines.extend(transistor(dev, pos))
    if not first:
        lines += [text("Fuente común PMOS", 1060, 145, .3),
                  text("Compensación Miller", 1060, 535, .3),
                  "C {sky130_fd_pr/cap_mim_m3_1.sym} 1120 620 0 0 "
                  "{name=CC model=cap_mim_m3_1 W=22 L=22 MF=1 spiceprefix=X}",
                  wire("N1", 1120, 550, 1120, 590), label("lc0", "N1", 1120, 550),
                  wire("VOUT", 1120, 650, 1120, 695), label("lc1", "VOUT", 1120, 695)]
    save(name, lines)

symbol = [f"K {{type=subcircuit\nformat=\"@name @pinlist @symname\"\ntemplate=\"name=X1\"}}",
          "F {}", "L 4 -100 -80 -100 80 {}", "L 4 -100 -80 100 0 {}",
          "L 4 100 0 -100 80 {}", text("+", -92, -40), text("−", -92, 20),
          text("IREF", -98, -9, .15), text("VDD", 8, -56, .15), text("GND", 8, 36, .15)]
for net, kind, x, y, _ in ports:
    endx, endy = (0, 40 if y > 0 else -40) if x == 0 else (-100 if x < 0 else 100, y)
    direction = {"ipin": "in", "opin": "out", "iopin": "inout"}[kind]
    symbol.append(f"L 4 {x} {y} {endx} {endy} {{}}")
    symbol.append(f"B 5 {x-2.5} {y-2.5} {x+2.5} {y+2.5} {{name={net} dir={direction}}}")
symbol_header = header.replace("K {}\n", "")
(base/f"{top}.sym").write_text(symbol_header + "\n".join(symbol) + "\n")

models = os.path.join(os.environ.get("PDK_ROOT", "/usr/local/share/pdk"), "sky130A", "libs.tech/ngspice/sky130.lib.spice")
banks = {
    "DC": ("Seguidor y barrido de entrada", "VINPUT VINP 0 1.03\nVFB VINN VOUT 0",
           "op\ndc VINPUT 1.03 0.2 -0.005\nwrdata dc_descendente.tsv v(vinp) v(vout) i(vdd)\n"
           "dc VINPUT 1.03 1.65 0.005\nwrdata dc.tsv v(vinp) v(vout) i(vdd)"),
    "AC": ("Ganancia diferencial en lazo abierto con polarización DC congelada",
           "VCM CM 0 1.0297313671016\nVDIFF DIFF 0 DC 0.0005372657968 AC 1\n"
           "EP VINP CM DIFF 0 0.5\nEN VINN CM DIFF 0 -0.5",
           "op\nac dec 100 1 10G\nwrdata ac.tsv v(vout)"),
    "ESTABILIDAD": ("Inyección serie con realimentación DC unitaria",
                   "VINPUT VINP 0 1.03\nVFB VINN VOUT DC 0 AC 1",
                   "op\nac dec 100 1 10G\nlet lazo=-v(vout)/v(vinn)\nwrdata lazo.tsv lazo"),
    "TRAN": ("Seguidor con escalones de 20 mV", 
             "VINPUT VINP 0 PULSE(1.02 1.04 1u 0.2n 0.2n 1u 2u)\nVFB VINN VOUT 0",
             "tran 0.5n 3u 0 0.5n\nwrdata tran.tsv v(vinp) v(vout)"),
    "RECHAZO": ("CMRR y PSRR de lazo abierto a punto DC congelado",
                "VCM CM 0 DC 1.0297313671016 AC 1\nVDIFF DIFF 0 DC 0.0005372657968\n"
                "EP VINP CM DIFF 0 0.5\nEN VINN CM DIFF 0 -0.5",
                "op\nac dec 100 1 10G\nwrdata modo_comun.tsv v(vout)\nwrite modo_comun.raw v(vout)\n"
                "alter @vcm[acmag]=0\nalter @vdd[acmag]=1\n"
                "ac dec 100 1 10G\nwrdata psrr.tsv v(vout)"),
}
for suffix, (title, stimuli, analysis) in banks.items():
    name = f"{top}_{suffix}"
    lines = [text(title, 0, -110, .4),
             text("IREF = 4 µA y CL = 100 fF externas al integrado", 0, -78),
             f"C {{{top}.sym}} 420 65 0 0 {{name=XDUT}}"]
    for i, (net, _, x, y, _) in enumerate(ports):
        lines.append(label(f"l{i}", "0" if net == "GND" else net, 420+x, 65+y, int(x>0)))
    def source(command, x, y):
        name, *tokens = command.split()
        count = 4 if name.startswith("E") else 2
        nets, value = tokens[:count], " ".join(tokens[count:])
        symbol = {"V": "vsource", "I": "isource", "C": "capa", "E": "vcvs"}[name[0]]
        coords = [(x, y-30), (x, y+30), (x-40, y-20), (x-40, y+20)]
        extra = " m=1" if symbol == "capa" else ""
        lines.append(f'C {{{symbol}.sym}} {x} {y} 0 0 {{name={name} value="{value}"{extra}}}')
        for j, (net, (xx, yy)) in enumerate(zip(nets, coords)):
            lines.append(label(f"l{name}{j}", net, xx, yy, int(j<2)))

    supply = "VDD VDD 0 DC 1.8 AC 0" if suffix == "RECHAZO" else "VDD VDD 0 1.8"
    commands = [supply, "IREF VDD IREF 4u", "CL VOUT 0 100f", *stimuli.splitlines()]
    for idx, command in enumerate(commands):
        x, y = [(90, 60), (90, 175), (680, 65), (100, 296), (310, 296),
                (510, 296), (710, 296)][idx]
        source(command, x, y)
    code = (f".lib {models} tt\n.temp 27\n.options klu reltol=1e-6 abstol=1e-15 vntol=1e-9\n"
            ".control\nset wr_singlescale\nset wr_vecnames\nset numdgt=12\n"
            f"{analysis}\nwrite {suffix.lower()}.raw all\nquit\n.endc")
    lines.append(f'C {{code_shown.sym}} 0 390 0 0 {{name=BANCO only_toplevel=true value="{code}"}}')
    save(name, lines)
