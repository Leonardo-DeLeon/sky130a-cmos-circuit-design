"""Ejecuta Ngspice en un directorio nuevo y conserva entradas y resultados."""
import argparse
from collections import OrderedDict
import gzip
import json
import os
from pathlib import Path
import re
import shutil
import subprocess

from stimulus import LIB, OPTIONS, functional, reset_aperture, startup, timing
from topology import PORTS, TOP

ROOT = Path(__file__).resolve().parents[1]
OUTER = ("clk", "rst", "q0", "q1", "q2", "q3", "vdd")
PRE = dict(qb="qb{bit}", d="xbit{bit}.d_jk", em="xbit{bit}.xstate.en_m",
           es="xbit{bit}.xstate.en_s", sm="xbit{bit}.xstate.xmaster.s",
           rm="xbit{bit}.xstate.xmaster.r", ss="xbit{bit}.xstate.xslave.s",
           rs="xbit{bit}.xstate.xslave.r", qm="xbit{bit}.xstate.qm")


def probes(run, mode):
    if mode == "post":
        return json.loads((run/"fisico"/"sondas_rc.json").read_text())
    points = dict(nrst="nrst", t1="q0", t2="t2", t3="t3")
    for bit in range(4):
        points.update({f"{key}{bit}": value.format(bit=bit) for key, value in PRE.items()})
        points[f"j{bit}"] = f"j{bit}" if bit else "nrst"
        points[f"k{bit}"] = f"k{bit}" if bit else "vdd"
        points[f"clk{bit}"] = "clk"
    return points


def simulate(run, mode, name, case, step=0.05, sparse=False, details=False, raw=True):
    netlist = run/"CONTADOR4.spice" if mode == "pre" else run/"fisico"/"CONTADOR4_RC.spice"
    cell = TOP if mode == "pre" else TOP+"_RC"
    content = netlist.read_text()
    assert re.search(rf"(?im)^\.subckt {cell} {' '.join(PORTS)}\s*$", content), netlist
    folder = run/mode/name
    folder.mkdir(parents=True)
    signals = {node: node for node in OUTER}
    inner = probes(run, mode)
    if details:
        signals.update({key: node if node in OUTER else f"xdut.{node}" for key,node in inner.items()})
    else:
        signals.update({key: node if node in OUTER else f"xdut.{node}" for key,node in inner.items() if key.startswith("qb")})
    # Las redes pre-layout CLK, J0, K0 y T1 son directamente los pines.
    if mode == "pre" and details:
        signals.update({f"clk{bit}": "clk" for bit in range(4)})
        signals["t1"], signals["k0"] = "q0", "vdd"
    nodes = [f"v({net})" for net in dict.fromkeys(signals.values())]
    (folder/"caso.json").write_text(json.dumps(dict(case=case.metadata(), signals=signals,
                                               step_ns=step, solver="SPARSE" if sparse else "KLU",
                                               mode=mode, model=LIB, netlist=str(netlist)),
                                               indent=2)+"\n")
    opt = OPTIONS.replace(" klu", "") if sparse else OPTIONS
    lines = [f"Banco {cell} {name}", f'.include "{netlist}"', f'.lib "{LIB}" tt', ".temp 27", opt,
             *(f"V{net} {net} 0 {case.source(net)}" for net in ("CLK","RST","VDD")),
             f"XDUT CLK RST Q0 Q1 Q2 Q3 VDD 0 {cell}",
             *(f"CQ{bit} Q{bit} 0 10f" for bit in range(4)),
             ".save " + " ".join(nodes), ".control", "set noaskquit",
             f"tran {step}n {case.stop}n 0 {step}n",
             "set wr_singlescale", "set wr_vecnames", "set numdgt=13",
             "wrdata ondas.tsv " + " ".join(nodes)]
    if raw:
        lines.append("write ondas.raw " + " ".join(nodes))
    (folder/"TB.spice").write_text("\n".join((*lines,"quit",".endc",".end"))+"\n")
    environment = dict(os.environ, PDK_ROOT="/usr/local/share/pdk", PDK="sky130A",
                       OMP_NUM_THREADS="1", OMP_THREAD_LIMIT="1")
    print(f"{mode}/{name} · {case.stop:.3f} ns · {opt}", flush=True)
    cmd = ["/usr/bin/time", "-v", "/usr/local/bin/ngspice", "-n", "-b", "TB.spice"]
    if not Path(cmd[0]).is_file():
        cmd = cmd[2:]
    (folder/"comando.txt").write_text(f"PWD={folder}\n{' '.join(cmd)}\n")
    with (folder/"ngspice.log").open("w") as log:
        result = subprocess.run(cmd, cwd=folder, env=environment,
                                stdout=log, stderr=subprocess.STDOUT)
    (folder/"exit.txt").write_text(f"{result.returncode}\n")
    diagnostic = (folder/"ngspice.log").read_text()
    assert result.returncode == 0 and not re.search(
        r"(?im)^\s*(error|fatal)|simulation\(s\) aborted|timestep too small|no such vector",
        diagnostic), folder
    wave = folder/"ondas.tsv"
    with wave.open("rb") as source, gzip.open(folder/"ondas.tsv.gz","wb",compresslevel=3) as target:
        shutil.copyfileobj(source,target)
    wave.unlink()
    return folder


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("run", type=Path)
    parser.add_argument("mode", choices=("pre","post"))
    parser.add_argument("case", choices=("nominal","arranque_fijo","arranque_rampa","pulso","reset"))
    parser.add_argument("--name")
    parser.add_argument("--sparse", action="store_true")
    parser.add_argument("--step", type=float, default=.05)
    parser.add_argument("--high", type=float, default=13)
    parser.add_argument("--low", type=float, default=13)
    parser.add_argument("--offset", type=float, default=0)
    parser.add_argument("--release", action="store_true")
    args = parser.parse_args()
    cases = OrderedDict(nominal=functional,
                        arranque_fijo=lambda: startup(False, 0),
                        arranque_rampa=lambda: startup(True, 1),
                        pulso=lambda: timing(args.high,args.low),
                        reset=lambda: reset_aperture(args.offset,args.release))
    simulate(args.run.resolve(), args.mode, args.name or args.case, cases[args.case](),
             step=args.step, sparse=args.sparse, details=args.case in ("nominal","reset"),
             raw=args.case in ("nominal","arranque_fijo","arranque_rampa"))


if __name__ == "__main__":
    main()
