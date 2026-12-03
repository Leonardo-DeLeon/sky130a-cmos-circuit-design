"""Estímulos reproducibles. Todos los tiempos de Python se expresan en ns."""
from pathlib import Path
import re

VDD = 1.8
SLEW = 0.100
STEP = 0.005
STOP = 205
MODELS = "/usr/local/share/pdk/sky130A/libs.tech/ngspice/sky130.lib.spice"
RISES = (20,40,60,80,100,120,140,160,180)
BITS = (0,1,0,1,0,1,0,1,1)
FALLS = tuple(t+10 for t in RISES)
FUNCTIONAL = {
    "clk": (0, tuple(sorted([(t,1) for t in RISES]+[(t,0) for t in FALLS]))),
    "d": (0, ((24,1),(26,0),(32,1),(44,0),(46,1),(52,0),(64,1),(66,0),
              (72,1),(84,0),(86,1),(90.04,0),(104,1),(106,0),(112,1),
              (124,0),(126,1),(132,0),(144,1),(146,0),(152,1),
              (164,0),(166,1),(174,0),(176,1),(184,0),(186,1),(195,0))),
}
PRE = dict(em="en_m", es="en_s", qm="qm", qmb="qmb",
           sm="xmaster.s", rm="xmaster.r", ss="xslave.s", rs="xslave.r")


def pwl(initial, events, slew=SLEW):
    parts = [f"0 {initial*VDD:g}"]
    bit = initial
    for mid, following in events:
        assert bit != following, (initial, mid, following)
        parts.extend((f"{mid-slew/2:.6f}n {bit*VDD:g}", f"{mid+slew/2:.6f}n {following*VDD:g}"))
        bit = following
    return "PWL(" + " ".join(parts) + ")"


def controls(stop, vectors, step=STEP):
    voltages = " ".join(f"v({net})" for net in vectors)
    return (f".lib {MODELS} tt\n.temp 27\n"
            ".options reltol=1e-5 abstol=1e-13 vntol=1e-7\n"
            ".control\nset wr_singlescale\nset wr_vecnames\nset numdgt=13\n"
            f"save {voltages}\ntran {step:g}n {stop:g}n 0 {step:g}n\n"
            f"wrdata ondas.tsv {voltages}\nquit\n.endc")


def netlist_ports(path, cell):
    text = path.read_text()
    match = re.search(rf"(?im)^\.subckt {cell} (.+)$", text)
    assert match and match[1].lower().split() == ["d","clk","q","qbar","vdd","gnd"], (path, match)
    return text


def deck(path, cell, netlist, cases, stop, direct=False, clock_slew=SLEW, nodes=None):
    """cases asocia identificador con (PWL D, PWL CLK)."""
    nodes = PRE if nodes is None else nodes
    vectors = []
    lines = ["Banco DFF_MS", f'.include "{netlist.resolve()}"', "VVDD VDD 0 1.8"]
    for key, signals in cases.items():
        name = f"x{key}"
        d, clk, q, qb = (f"{net}_{key}" for net in ("d","clk","q","qb"))
        lines.extend((f"Vd{key} {d} 0 {pwl(*signals['d'])}",
                      f"Vclk{key} {clk} 0 {pwl(*signals['clk'], slew=clock_slew)}",
                      f"{name} {d} {clk} {q} {qb} VDD 0 {cell}",
                      f"Cq{key} {q} 0 10f", f"Cb{key} {qb} 0 10f"))
        vectors.extend((d,clk,q,qb))
        if nodes:
            vectors.extend(clk if direct and key_node == "es" else f"{name}.{value}"
                           for key_node,value in nodes.items())
    vectors = tuple(dict.fromkeys(vectors))
    path.write_text("\n".join([*lines, controls(stop,vectors), ".end"])+"\n")


def timing_case(kind, bit, offset):
    # Q previo opuesto a bit. La primera subida inicializa el esclavo.
    initial = 1-bit
    if kind == "setup":
        return dict(d=(initial,((40-offset,bit),)), clk=(0,((12,1),(22,0),(40,1),(52,0))))
    if kind == "hold":
        return dict(d=(initial,((30,bit),(40+offset,initial))), clk=(0,((12,1),(22,0),(40,1),(52,0))))
    if kind == "high":
        return dict(d=(initial,((30,bit),)), clk=(0,((12,1),(22,0),(40,1),(40+offset,0))))
    assert kind == "low"
    return dict(d=(initial,((35,bit),)), clk=(0,((12,1),(40-offset,0),(40,1),(52,0))))


def race_case(bit, offset, edge):
    # D comienza conocido y cambia alrededor de un flanco bajo prueba.
    # Q debe retener el valor anterior después de la subida o en la bajada.
    t = 40 if edge == "rise" else 50
    return dict(d=(bit,((t+offset,1-bit),)),clk=(0,((12,1),(22,0),(40,1),(50,0),(60,1),(68,0))))
