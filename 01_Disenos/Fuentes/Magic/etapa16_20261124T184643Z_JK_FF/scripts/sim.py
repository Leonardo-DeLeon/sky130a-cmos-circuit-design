"""Ejecuta los bancos nominales y los barridos en Ngspice."""
import argparse
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
import gzip
import json
import os
from pathlib import Path
import re
import shutil
import subprocess

from bench import PRE, STEP, STOP, deck, functional, startup, timing

OFFSETS = {
    "setup": (-1,-.50,-.30,-.20,-.10,0,.05,.10,.15,.20,.30,.40,.50,.60,.75,1,1.25,1.5,2,2.5,3,4,5),
    "hold": (-6,-5,-4,-3,-2.5,-2,-1.5,-1.25,-1,-.75,-.60,-.50,-.40,-.30,-.20,-.15,-.10,-.05,0,.05,.10,.20,.50,1),
    "high": (.15,.25,.35,.45,.55,.65,.8,1,1.25,1.5,1.75,2,2.5,3,3.5,4,5,6,8,10),
    "low": (.15,.25,.35,.45,.55,.65,.8,1,1.25,1.5,1.75,2,2.5,3,3.5,4,5,6,8,10),
}
ENV = dict(os.environ, PDK_ROOT="/usr/local/share/pdk", PDK="sky130A",
           OMP_NUM_THREADS="1", OMP_THREAD_LIMIT="1")


def simulate_batch(folder, cell, netlist, nodes, cases, stop, ramp, step=STEP, klu=False, selected_models=False):
    folder.mkdir()
    (folder/"cases.json").write_text(json.dumps(cases,indent=2)+"\n")
    deck(folder/"TB.spice",cell,netlist,{key: signals for key,(signals,_) in cases.items()},
         stop,nodes,ramp,step,klu,selected_models)
    with (folder/"ngspice.log").open("w") as log:
        proc = subprocess.run(["/usr/local/bin/ngspice","-n","-b","TB.spice"],
                              cwd=folder, env=ENV, stdout=log, stderr=subprocess.STDOUT)
    (folder/"exit.txt").write_text(f"{proc.returncode}\n")
    raw = folder/"ondas.tsv"
    diagnostic = (folder/"ngspice.log").read_text()
    assert proc.returncode == 0 and raw.exists() and not re.search(
        r"(?im)^\s*(error|fatal)|simulation\(s\) aborted|timestep too small",diagnostic
    ), folder
    with raw.open("rb") as source, gzip.open(folder/"ondas.tsv.gz","wb",compresslevel=3) as target:
        shutil.copyfileobj(source,target)
    raw.unlink()


def simulate(run, mode, scope, workers, fast_timing, selected_models, resume):
    cell = "JK_FF" if mode == "pre" else "JK_FF_RC"
    netlist = run/"JK_FF.spice" if mode == "pre" else run/"fisico"/"JK_FF_RC.spice"
    assert re.search(rf"(?im)^\.subckt {cell} j k clk q qbar vdd gnd\s*$",netlist.read_text())
    nodes = PRE if mode == "pre" else json.loads((run/"fisico"/"sondas_rc.json").read_text())
    out = run/mode
    out.mkdir(exist_ok=True)
    jobs = []
    if scope in ("all", "functional"):
        jobs.append(("functional", nodes, {"func": (functional(), {})}, STOP, False))
        jobs.append(("startup", nodes,{f"boot{target}": (startup(target), dict(target=target))
                                       for target in (0,1)}, 81, True))
    if scope in ("all", "timing"):
        for kind, offsets in OFFSETS.items():
            for pin in (("j","k") if kind in ("setup","hold") else ("pulse",)):
                for target in (0,1):
                    for start in range(0,len(offsets),8):
                        cases = {}
                        for i,offset in enumerate(offsets[start:start+8],start):
                            signals,initial,_,input_time = timing(kind,pin,target,offset)
                            cases[f"c{i:02}"] = signals, dict(kind=kind,pin=pin,target=target,
                                initial=initial,offset_ns=offset,input_time_ns=input_time)
                        # Registra D para los barridos, además de los nodos externos.
                        jobs.append((f"{kind}_{pin}_{target}_{start:02}",{"d":nodes["d"]},cases,74,False))
    print(f"{mode} {scope}: {len(jobs)} bancos",flush=True)
    timing_dir = out/"temporal_klu" if fast_timing else out
    timing_dir.mkdir(exist_ok=True)
    attempts = run/"intentos"/f"{mode}_{scope}_{datetime.now(timezone.utc):%Y%m%dT%H%M%SZ}"
    with ThreadPoolExecutor(max_workers=workers) as pool:
        futures = []
        for name,probes,cases,stop,ramp in jobs:
            timing_job = name.split("_")[0] in OFFSETS
            fast = timing_job and fast_timing
            folder = (timing_dir if timing_job else out)/name
            if resume and folder.exists():
                exit_code, waves = folder/"exit.txt", folder/"ondas.tsv.gz"
                if exit_code.is_file() and exit_code.read_text().strip()=="0" and waves.is_file():
                    if subprocess.run(["gzip","-t",str(waves)],check=False).returncode==0:
                        continue
                attempts.mkdir(parents=True,exist_ok=True)
                folder.rename(attempts/folder.name)
            futures.append(pool.submit(simulate_batch,folder,cell,netlist,probes,cases,stop,ramp,
                                       .020 if fast else STEP,fast,selected_models))
        for future in futures:
            future.result()


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("run",type=Path)
    parser.add_argument("mode",choices=("pre","post"))
    parser.add_argument("scope",choices=("all","functional","timing"),default="all",nargs="?")
    parser.add_argument("--workers",type=int,default=4)
    parser.add_argument("--fast-timing",action="store_true")
    parser.add_argument("--selected-models",action="store_true")
    parser.add_argument("--resume",action="store_true")
    args = parser.parse_args()
    simulate(args.run.resolve(),args.mode,args.scope,args.workers,args.fast_timing,
             args.selected_models,args.resume)
