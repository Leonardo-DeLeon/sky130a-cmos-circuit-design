"""Ejecuta Ngspice en carpetas separadas y conserva bancos, logs y ondas."""
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from itertools import islice
from pathlib import Path
import argparse
import gzip
import json
import os
import re
import shutil
import subprocess

from bench import FUNCTIONAL, PRE, SLEW, STOP, deck, netlist_ports, race_case, timing_case

OFFSETS = {
    "setup": (-1,-.5,-.30,-.20,-.15,-.10,-.075,-.05,-.025,0,.025,.05,.075,.10,.15,.20,.30,.40,.50,.65,.80,1,1.5,2,3),
    "hold": (-1,-.75,-.50,-.40,-.30,-.25,-.20,-.15,-.10,-.075,-.05,-.025,0,.025,.05,.075,.10,.15,.20,.30,.40,.60,1,2),
    "high": (.15,.20,.30,.40,.50,.60,.70,.80,.90,1,1.15,1.30,1.50,1.75,2,2.5,3,4,6,8),
    "low": (.15,.20,.30,.40,.50,.60,.70,.80,.90,1,1.15,1.30,1.50,1.75,2,2.5,3,4,6,8),
}
RACE_OFFSETS = (-.3,-.15,-.075,0,.05,.075,.10,.15,.20,.30,.50,.80,1.25,2)
ENV = dict(os.environ, PDK_ROOT="/usr/local/share/pdk", PDK="sky130A", OMP_NUM_THREADS="1",
           OMP_THREAD_LIMIT="1")


def batch(folder, cell, netlist, suite, params, stop, nodes, clock_slew=SLEW):
    folder.mkdir()
    cases = {}
    for index, (bit, delta) in enumerate(params):
        if suite == "functional":
            case = FUNCTIONAL
        elif suite.startswith("race"):
            case = race_case(bit, delta, suite.split("_")[1])
        else:
            case = timing_case(suite, bit, delta)
        cases[f"c{index:02}"] = case
    (folder/"cases.json").write_text(json.dumps(dict(suite=suite, clock_slew_ns=clock_slew, params=params, signals=cases), indent=2)+"\n")
    deck(folder/"TB.spice", cell, netlist, cases, stop, cell=="DFF_DIRECT", clock_slew=clock_slew, nodes=nodes)
    with (folder/"ngspice.log").open("w") as log:
        proc = subprocess.run(["/usr/local/bin/ngspice","-n","-b","TB.spice"], cwd=folder, env=ENV,
                              stdout=log, stderr=subprocess.STDOUT)
    (folder/"exit.txt").write_text(f"{proc.returncode}\n")
    raw = folder/"ondas.tsv"
    diagnostic = (folder/"ngspice.log").read_text()
    assert proc.returncode == 0 and raw.exists() and not re.search(
        r"(?im)^\s*(error|fatal)|simulation\(s\) aborted|timestep too small", diagnostic
    ), folder
    with raw.open("rb") as src, gzip.open(folder/"ondas.tsv.gz","wb",compresslevel=3) as dst:
        shutil.copyfileobj(src, dst)
    raw.unlink()


def simulate(run, mode, scope, resume=False, workers=4, families=OFFSETS):
    cell = {"pre":"DFF_MS","direct":"DFF_DIRECT","post":"DFF_MS_RC"}[mode]
    netlist = run/("fisico" if mode=="post" else "")/f"{cell}.spice"
    netlist_ports(netlist, cell)
    out = run/mode
    out.mkdir(exist_ok=True)
    nodes = json.loads((run/"fisico"/"sondas_rc.json").read_text()) if mode=="post" else PRE
    jobs = []
    if scope in ("all","initial"):
        jobs.append((out/"functional", cell, netlist, "functional", [(0,0)], STOP, nodes))
        for suite in ("race_rise","race_fall"):
            for bit in (0,1):
                jobs.append((out/f"{suite}_{bit}", cell, netlist, suite,
                             [(bit,x) for x in RACE_OFFSETS], 72, nodes))
    if scope in ("all","timing") and mode!="direct":
        for suite in families:
            offsets = OFFSETS[suite]
            for bit in (0,1):
                for start in range(0,len(offsets),12):
                    params = [(bit,x) for x in islice(offsets,start,start+12)]
                    jobs.append((out/f"{suite}_{bit}_{start:02}",cell,netlist,suite,params,65,{}))
    if resume:
        pending=[]
        attempts=run/"intentos"/mode
        stamp=datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
        for args in jobs:
            folder=args[0]
            if folder.exists():
                raw,code=folder/"ondas.tsv.gz",folder/"exit.txt"
                if (raw.is_file() and code.is_file() and code.read_text().strip()=="0"
                        and subprocess.run(["gzip","-t",str(raw)],check=False).returncode==0):
                    continue
                attempts.mkdir(exist_ok=True,parents=True)
                folder.rename(attempts/f"{stamp}_{folder.name}")
            pending.append(args)
        jobs=pending
    print(f"{mode} {scope} bancos pendientes={len(jobs)} trabajadores={workers}",flush=True)
    with ThreadPoolExecutor(max_workers=workers) as pool:
        futures = [pool.submit(batch,*args) for args in jobs]
        for future in futures:
            future.result()


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("run", type=Path)
    parser.add_argument("mode", choices=("pre","post","direct"))
    parser.add_argument("scope", choices=("initial","timing","all"), default="all", nargs="?")
    parser.add_argument("--resume",action="store_true")
    parser.add_argument("--workers",type=int,default=4)
    parser.add_argument("--families",nargs="+",choices=tuple(OFFSETS),default=tuple(OFFSETS))
    args = parser.parse_args()
    simulate(args.run.resolve(), args.mode, args.scope, args.resume,args.workers,args.families)
