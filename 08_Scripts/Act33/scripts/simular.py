"""Bancos de arranque, oscilación, carga y temporización en corridas aisladas."""
from concurrent.futures import ThreadPoolExecutor
import csv
from dataclasses import asdict, dataclass, replace
import json
import os
from pathlib import Path
import re
import shlex
import subprocess
import sys

import medir

RUN = Path.cwd()
MODE = sys.argv[1]
MAIN = sys.argv[2] == "principal"
TECH = Path(os.environ["PDK_ROOT"], os.environ["PDK"], "libs.tech")
LIB = TECH / "ngspice/sky130.lib.spice"
REF = RUN / "xschem/RING5.spice"
EXTRACTED = RUN / "fisico/RING5_RC.spice"
INV = RUN / "xschem/inver.spice"
BENCH = RUN / "xschem/TB_RETARDOS.spice"
CONDITIONS = json.loads((Path(__file__).with_name("criterios.json")).read_text())
STEP = CONDITIONS["paso_max_nominal_ps"]
FINE = CONDITIONS["convergencia"]["paso_fino_ps"]
DEST = RUN / MODE
DEST.mkdir(exist_ok=False)


@dataclass(frozen=True)
class Case:
    name: str
    startup: str = "pos"
    cap: float = 10
    vdd: float = 1.8
    temp: int = 27
    corner: str = "tt"
    stages: int = 5
    buffer: int = 3
    step: float = STEP
    reltol: float = 1e-5
    method: str = "trap"

    @property
    def ready(self):
        return {"constant": 0., "ramp": 2.1e-9, "pos": .14e-9, "neg": .14e-9}[self.startup]

    @property
    def supply(self):
        if self.startup == "ramp":
            return f"PWL(0 0 0.1n 0 2.1n {self.vdd})"
        return str(self.vdd)


def tab(path, rows):
    if rows:
        keys = list(dict.fromkeys(k for row in rows for k in row))
        with path.open("w", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=keys)
            writer.writeheader()
            writer.writerows(rows)


def dump(path, data):
    path.write_text(json.dumps(data, indent=2, allow_nan=False) + "\n")


def task(name, deck, via_raw=True):
    directory = DEST / name
    directory.mkdir()
    path = directory / "banco.spice"
    path.write_text(deck)
    cmd = [os.environ.get("SKY130_NGSPICE", "ngspice"), "-n", "-b"]
    if via_raw:
        cmd += ["-r", "ondas.raw"]
    cmd += [path.name]
    with (directory/"ngspice.log").open("w") as log:
        code = subprocess.run(cmd, cwd=directory, stdout=log, stderr=subprocess.STDOUT).returncode
    (directory/"comando.log").write_text(f"CWD={directory}\n{shlex.join(cmd)}\nexit={code}\n")
    contents = (directory/"ngspice.log").read_text()
    assert code == 0 and not re.search(r"error[: ]|aborted|no such vector|timestep too small", contents, re.I), directory
    return directory


def def_only(path):
    return re.sub(r"^\.end\s*$", "", path.read_text(), flags=re.M).rstrip()


def special_ring(case):
    # La comparación eléctrica cambia solo la cantidad de celdas. El terminal
    # de observación de la variante sin buffer es el propio último nodo.
    internal = [f"N{i}" for i in range(1,case.stages+1)]
    loop = internal if case.buffer else internal[:-1] + ["OUT"]
    elements = [f"x{i} {a} VDD GND {b} inver"
                for i,(a,b) in enumerate(zip(loop[-1:]+loop[:-1],loop),1)]
    elements += [f"xbuf{i} {loop[-1]} VDD GND OUT inver" for i in range(1,case.buffer+1)]
    body = "\n".join(elements)
    return f".subckt RING5 VDD GND OUT\n{body}\n.ends\n{def_only(INV)}"


def run_ring(case):
    nominal_shape = case.stages == 5 and case.buffer == 3
    assert MODE == "pre" or nominal_shape
    points = {f"N{i}": f"xosc.n{i}" for i in range(1,case.stages+1)}
    if not case.buffer:
        points[f"N{case.stages}"] = "out"
    points["OUT"] = "out"
    top = "RING5_FLAT" if MODE == "post" else "RING5"
    perturb = ""
    if case.startup in {"pos", "neg"}:
        direction = "1u" if case.startup == "pos" else "-1u"
        spot = points[f"N{case.stages}"]
        perturb = f"IARR 0 {spot} PWL(0 0 0.100n 0 0.105n {direction} 0.135n {direction} 0.140n 0)"
    model = (EXTRACTED if MODE == "post" else REF)
    definition = f'.include "{model}"' if nominal_shape else special_ring(case)
    saved = " ".join("v(" + node + ")" for node in dict.fromkeys(points.values()))
    cap = f"CLOAD OUT 0 {case.cap}f" if case.cap > 0 else ""
    deck = f"""RING5 {MODE} {case.name}
.lib "{LIB}" {case.corner}
.temp {case.temp}
.options reltol={case.reltol} abstol=1e-13 vntol=1e-7 plotwinsize=0 method={case.method}
{definition}
VVDD VDD 0 {case.supply}
xosc VDD 0 OUT {top}
{cap}
{perturb}
.save v(vdd) i(vvdd) {saved}
.tran {case.step}p 55n 0 {case.step}p
.end
"""
    path = task(case.name, deck)
    drivers = [(f"N{case.stages}", "OUT")] if case.buffer else []
    result, delays, periods = medir.ring(path/"ondas.raw", points, case.vdd, case.ready, drivers)
    if perturb:
        trace = medir.raw(path/"ondas.raw")
        time = trace["time"]
        signal = trace["v(" + points[f"N{case.stages}"] + ")"]
        beginning = CONDITIONS["pulso"]["inicio_ns"] * 1e-9
        quiet = signal[time <= beginning]
        result["excursion_pre_pulso_mV"] = float((quiet.max()-quiet.min())*1e3)
        result["delta_N_5ps_mV"] = float((medir.np.interp(beginning+5e-12,time,signal)-quiet[0])*1e3)
        if case.name in {"C_pos","C_neg"}:
            assert result["excursion_pre_pulso_mV"] <= 1
            assert (1 if case.startup == "pos" else -1)*result["delta_N_5ps_mV"] > 0
    result.update(asdict(case))
    dump(path/"medidas.json", result)
    tab(path/"retardos.csv", delays)
    tab(path/"periodos.csv", periods)
    if result.get("señales"):
        tab(path/"nodos.csv", [dict(nodo=k, **v) for k,v in result["señales"].items()])
    return result


def initial_inverse():
    initial = BENCH.read_text()
    assert "VQ VDRV VGATE 0" in initial, initial
    dc_deck = re.sub(r"^VIN VIN 0 PULSE[^\n]+", "VIN VIN 0 0", initial, flags=re.M)
    dc_deck = re.sub(r"^\.save .+$", ".save v(vin) v(vdrv) i(vvdd)", dc_deck, flags=re.M)
    dc_deck = re.sub(r"^\.tran .+$", ".dc VIN 0 1.8 0.0002", dc_deck, flags=re.M)
    dc_run = task("INV_DC", dc_deck)
    result = medir.dc(dc_run/"ondas.raw")
    dump(dc_run/"medidas.json", result)
    return [inverse_run("INV_FO1_inicial", initial)]


def inverse_run(name, deck):
    case = task(name, deck)
    result = dict(caso=name, **medir.inverter(case/"ondas.raw", 1.8))
    dump(case/"medidas.json", result)
    return result


def main():
    if MODE == "pre":
        inverse = initial_inverse()
    nominal = run_ring(Case("C_pos"))
    assert nominal["oscilacion_sostenida"] and nominal["Vout_util"], nominal
    if MODE == "pre":
        # Se reutiliza la VTC de la corrida inicial. Los retardos se repiten
        # usando el slew medido dentro del anillo, sin carga artificial de 10 fF.
        signal = nominal["señales"]["N2"]
        initial = BENCH.read_text()
        rise, fall = signal["tr_ps"]/.8, signal["tf_ps"]/.8
        adjusted = re.sub(r"^VIN VIN 0 PULSE[^\n]+",
                          f"VIN VIN 0 PULSE(0 1.8 2n {rise:.10g}p {fall:.10g}p 1n 2.2n)",
                          initial, flags=re.M)
        buf = ("xB1 VDRV VDD 0 VBUF inver\nxB2 VDRV VDD 0 VBUF inver\n"
               "xB3 VDRV VDD 0 VBUF inver\nCBUF VBUF 0 10f")
        with ThreadPoolExecutor(max_workers=2) as workers:
            a = workers.submit(inverse_run, "INV_FO1_slew_anillo", adjusted)
            b = workers.submit(inverse_run, "INV_FO4_slew_anillo", adjusted.replace(".tran", buf+"\n.tran",1))
            inverse += [a.result(), b.result()]
        tab(DEST/"inversor.csv", inverse)
    case = Case("C_neg", startup="neg")
    group = [replace(case, name="A_constante", startup="constant"), replace(case, name="B_rampa", startup="ramp"),
             case]
    if MAIN:
        group += [
            Case("C_fino", step=FINE), Case("C_tolerancia", step=FINE, reltol=1e-6),
            Case("C_gear", step=FINE, reltol=1e-6, method="gear"),
            Case("carga_1f", cap=1), Case("carga_50f", cap=50), Case("carga_100f", cap=100),
            Case("VDD_1p65", vdd=1.65), Case("VDD_1p72", vdd=1.72), Case("VDD_1p85", vdd=1.85),
            Case("temp_m20", temp=-20), Case("temp_85", temp=85),
            Case("proceso_SS", corner="ss"), Case("proceso_FF", corner="ff"),
        ]
        if MODE == "pre":
            group += [Case("anillo_3", stages=3), Case("anillo_7", stages=7),
                      Case("anillo_5_sin_buffer", buffer=0, cap=0),
                      Case("anillo_5_sin_buffer_10f", buffer=0)]
    with ThreadPoolExecutor(max_workers=3) as workers:
        results = [nominal, *workers.map(run_ring, group)]
    dump(DEST/"resumen.json", results)
    rows = []
    for res in results:
        row = {k:v for k,v in res.items() if not isinstance(v,(dict,list))}
        for key, val in res.get("señales",{}).get("OUT",{}).items():
            row[f"OUT_{key}"] = val
        rows.append(row)
    tab(DEST/"resumen.csv", rows)
    print(f"{MODE} · {len(results)} casos · {nominal['frecuencia_MHz']:.6f} MHz")


if __name__ == "__main__":
    main()
