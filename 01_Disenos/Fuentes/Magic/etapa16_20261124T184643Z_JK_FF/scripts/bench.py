"""Estímulos y bancos del JK. Los tiempos se expresan en ns."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "referencias"))
from bench_dff import MODELS, SLEW, STEP, controls, pwl

PORTS = ("J", "K", "CLK", "Q", "Qbar", "VDD", "GND")
PRE = dict(d="d_jk", kb="kb", a="j_qbar", b="kb_q",
           em="xstate.en_m", es="xstate.en_s", qm="xstate.qm",
           sm="xstate.xmaster.s", rm="xstate.xmaster.r",
           ss="xstate.xslave.s", rs="xstate.xslave.r")
# Incluye las ocho filas de la tabla característica y seis toggles consecutivos.
SEQUENCE = ((0,1), (0,0), (1,0), (0,0), (0,1), (1,0),
            (1,1), (1,1), (1,1), (1,1), (1,1), (1,1),
            (0,0), (0,1), (0,1), (1,0), (1,0))
RISES = tuple(24 + 26*i for i in range(len(SEQUENCE)))
FALLS = tuple(t+13 for t in RISES)
STOP = RISES[-1] + 24
DEADLINE = 10.0


def events(initial, samples):
    previous = initial
    result = []
    for t, value in sorted(samples):
        if value != previous:
            result.append((t, value))
        previous = value
    return initial, result


def functional():
    signals = {"clk": events(0, [(t,1) for t in RISES] + [(t,0) for t in FALLS])}
    for index, node in enumerate(("j", "k")):
        samples = []
        for i, (t, jk) in enumerate(zip(RISES, SEQUENCE)):
            level = jk[index]
            samples.append((t-6, level))
            if i in (0, 1, 2, 3, 4, 12, 13, 14, 15, 16):
                samples.extend(((t+10.5,1-level), (t+13.2,level),
                                (t+15.0,1-level), (t+17.0,level)))
        signals[node] = events(SEQUENCE[0][index], samples)
    return signals


def timing(kind, pin, target, offset):
    init = int(pin == "k")
    if pin == "pulse":
        init = 1-target
    j0, k0 = (1,0) if init else (0,1)
    clocks = [(14,1), (28,0), (52,1), (68,0)]
    if kind in ("high", "low"):
        if kind == "high":
            clocks[-1] = (52+offset,0)
        else:
            clocks[1] = (52-offset,0)
        # D cambia desde el estado inicial durante el HIGH previo.
        return dict(j=events(j0, [(31,1)]), k=events(k0, [(31,1)]),
                    clk=events(0,clocks)), init, target, None
    active = target if pin == "j" else 1-target
    start = 1-active if kind == "setup" else active
    time = 52-offset if kind == "setup" else 52+offset
    changed = active if kind == "setup" else 1-active
    # J es observable con Q=0 y K=1. K es observable con Q=1 y J=0.
    samples = [(36,start), (time,changed)]
    signals = dict(j=events(j0, samples if pin == "j" else [(34,0)]),
                   k=events(k0, samples if pin == "k" else [(34,1)]),
                   clk=events(0,clocks))
    return signals, init, target, time


def startup(target):
    return dict(j=(target, ()), k=(1-target, ()),
                clk=(0, ((24,1), (39,0), (57,1), (72,0))))


def deck(path, cell, netlist, cases, stop, nodes, ramp=False, step=STEP, klu=False, selected_models=False):
    source = "PWL(0 0 5n 1.8)" if ramp else "1.8"
    vectors = []
    lines = ["Banco JK_FF", f'.include "{netlist.resolve()}"', f"VVDD VDD 0 {source}"]
    for key, signals in cases.items():
        j,k,clk,q,qbar = (f"{net}_{key}" for net in ("j","k","clk","q","qb"))
        for pin, net in zip(("j","k","clk"), (j,k,clk)):
            spec = pwl(*signals[pin])
            if ramp and signals[pin][0] == 1:
                assert not signals[pin][1]
                spec = source
            lines.append(f"V{pin}{key} {net} 0 {spec}")
        name = f"x{key}"
        lines.extend((f"{name} {j} {k} {clk} {q} {qbar} VDD 0 {cell}",
                      f"Cq{key} {q} 0 10f", f"Cb{key} {qbar} 0 10f"))
        vectors.extend((j,k,clk,q,qbar))
        vectors.extend(f"{name}.{path}" for path in nodes.values())
    control = controls(stop,vectors,step=step)
    if selected_models:
        model_file = Path(__file__).resolve().parents[1]/"referencias"/"sky130_tt_jk.inc"
        control = control.replace(f".lib {MODELS} tt",f'.include "{model_file}"',1)
    if klu:
        control = control.replace(".options ", ".options klu ", 1)
    path.write_text("\n".join([*lines, control, ".end"])+"\n")
