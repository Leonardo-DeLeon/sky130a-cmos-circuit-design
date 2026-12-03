"""Genera el esquema jerárquico y los bancos editables de Xschem."""
import os
from pathlib import Path

DESIGN = Path(__file__).resolve().parents[1] / "diseno"
HEADER = "v {xschem version=3.4.8RC file_version=1.3}\nG {}\n{kind}\nV {}\nS {}\nF {}\nE {}\n"
LIB = os.path.join(os.environ.get("PDK_ROOT", "/usr/local/share/pdk"), "sky130A", "libs.tech/ngspice/sky130.lib.spice")
OPTIONS = ".options reltol=1e-5 abstol=1e-13 vntol=1e-7 plotwinsize=0 method=trap"
PERTURB = "PWL(0 0 0.100n 0 0.105n 1u 0.135n 1u 0.140n 0)"


def part(sym, x, y, attrs, flip=0):
    return f"C {{{sym}.sym}} {x} {y} 0 {flip} {{{attrs}}}"


def wire(x0, y0, x1, y1, label):
    return f"N {x0} {y0} {x1} {y1} {{lab={label}}}"


def pin(x, y, net, flip=0):
    return part("lab_pin", x, y, f"name=l{net}_{x}_{y} lab={net}", flip)


def text(x, y, value, size=0.30):
    return f"T {{{value}}} {x} {y} 0 0 {size} {size} {{}}"


def write(name, lines, kind="K {}"):
    (DESIGN / name).write_text(HEADER.replace("{kind}", kind) + "\n".join(lines) + "\n")


def inverter(x, y, name, source, output, supply="VDD", ground="GND"):
    return [part("inver", x, y, f"name={name}"), pin(x - 120, y, source),
            pin(x, y - 100, supply), pin(x, y + 100, ground), pin(x + 120, y, output, 1)]


def ring():
    lines = [text(0, -210, "RING5 · Oscilador CMOS SKY130A", 0.52),
             text(0, -150, "Cinco etapas en el lazo"), text(1570, -150, "Buffer · tres celdas en paralelo")]
    for stage in range(1, 6):
        x = 120 + 300 * (stage - 1)
        lines += [part("inver", x, 0, f"name=x{stage}"),
                  pin(x, -100, "VDD"), pin(x, 100, "GND")]
        if stage < 5:
            net = f"N{stage}"
            lines += [wire(x + 120, 0, x + 150, 0, net), pin(x + 150, 0, net),
                      wire(x + 150, 0, x + 180, 0, net)]
    for part_number, y in enumerate((0, 240, 480), 1):
        lines += [part("inver", 1730, y, f"name=xbuf{part_number}"),
                  pin(1730, y - 100, "VDD"), pin(1730, y + 100, "GND"),
                  wire(1540, y, 1610, y, "N5"), wire(1850, y, 1900, y, "OUT")]
    lines += [
        wire(1440, 0, 1470, 0, "N5"), wire(1470, 0, 1540, 0, "N5"),
        pin(1470, 0, "N5"), wire(1470, 0, 1470, 175, "N5"),
        wire(1470, 175, 0, 175, "N5"), wire(0, 175, 0, 0, "N5"),
        wire(1540, 0, 1540, 240, "N5"), wire(1540, 240, 1540, 480, "N5"),
        wire(1900, 0, 1900, 240, "OUT"), wire(1900, 240, 1900, 480, "OUT"),
        part("iopin", 10, -100, "name=p1 lab=VDD"),
        part("iopin", 10, 100, "name=p2 lab=GND"),
        wire(10, -100, 120, -100, "VDD"), wire(10, 100, 120, 100, "GND"),
        part("opin", 1960, 0, "name=p3 lab=OUT"), wire(1900, 0, 1960, 0, "OUT"),
    ]
    write("RING5.sch", lines)
    write("RING5.sym", [
        "B 4 -80 -50 80 50 {}", "L 4 0 -50 0 -80 {}", "L 4 0 50 0 80 {}",
        "L 4 80 0 110 0 {}", "B 5 -2.5 -82.5 2.5 -77.5 {name=VDD dir=inout}",
        "B 5 -2.5 77.5 2.5 82.5 {name=GND dir=inout}",
        "B 5 107.5 -2.5 112.5 2.5 {name=OUT dir=out}",
        "T {@symname} -58 -11 0 0 0.30 0.30 {}", "T {@name} 10 15 0 0 0.23 0.23 {}",
    ], kind='K {type=subcircuit\nformat="@name @pinlist @symname"\ntemplate="name=xosc"}')


def code(x, y, value):
    return part("code_shown", x, y, f'name=SIM only_toplevel=true value="{value}"')


def ring_bench(name, title, supply, perturb=None, sweep=False):
    lines = [text(0, -140, title, 0.46), part("RING5", 250, 0, "name=xosc"),
             pin(250, -80, "VDD"), pin(250, 80, "0"), pin(360, 0, "OUT", 1),
             part("vsource", 30, 0, f'name=VVDD value="{supply}"'),
             pin(30, -30, "VDD"), pin(30, 30, "0"),
             part("capa", 420, 0, "name=CLOAD value=10f m=1"),
             pin(420, -30, "OUT"), pin(420, 30, "0")]
    preamble = f".lib {LIB} tt\n.temp 27\n{OPTIONS}\n.save v(VDD) v(OUT) i(VVDD) " + " ".join(
        f"v(xosc.n{i})" for i in range(1, 6))
    if perturb:
        preamble += f"\nIARR 0 xosc.n5 {perturb}"
    if sweep:
        commands = ["", ".control"]
        for ff in (1, 10, 50, 100):
            commands += [f"alter CLOAD = {ff}f", "tran 2p 55n 0 2p", f"write carga_{ff}f.raw all"]
        commands += ["quit", ".endc"]
        analyze = "\n".join(commands)
    else:
        analyze = "\n.tran 2p 55n 0 2p"
    lines.append(code(0, 145, preamble + analyze))
    write(name + ".sch", lines)


def inverse_bench():
    lines = [text(0, -200, "Retardos · Inversor con carga de la siguiente etapa", 0.46),
             *inverter(440, 0, "xdut", "VIN", "VDRV", ground="0"),
             *inverter(800, 0, "xrec", "VGATE", "VRX", ground="0"),
             part("vsource", 620, -120, "name=VQ value=0"),
             pin(620, -150, "VDRV"), pin(620, -90, "VGATE"),
             *inverter(1160, 0, "xterm", "VRX", "VTERM", ground="0"),
             part("vsource", 30, 0, 'name=VIN value="PULSE(0 1.8 2n 70p 70p 1n 2.2n)"'),
             pin(30, -30, "VIN"), pin(30, 30, "0"),
             part("vsource", 30, 140, "name=VVDD value=1.8"),
             pin(30, 110, "VDD"), pin(30, 170, "0"),
             code(350, 155, f".lib {LIB} tt\n.temp 27\n{OPTIONS}\n"
                  ".save v(VIN) v(VDRV) v(VGATE) v(VRX) v(VTERM) i(VQ)\n.tran 2p 14n 0 2p")]
    write("TB_RETARDOS.sch", lines)


if __name__ == "__main__":
    ring()
    ring_bench("TB_CONSTANTE", "A · Alimentación constante, sin condiciones iniciales", "1.8")
    ring_bench("TB_ARRANQUE", "B · Arranque por rampa de alimentación", "PWL(0 0 0.1n 0 2.1n 1.8)")
    ring_bench("TB_ESTACIONARIO", "C · Perturbación única, seguida de oscilación libre", "1.8", PERTURB)
    ring_bench("TB_CARGA", "Influencia de la carga externa en OUT", "1.8", PERTURB, sweep=True)
    inverse_bench()
