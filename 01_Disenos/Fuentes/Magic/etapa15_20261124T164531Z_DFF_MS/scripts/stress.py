"""Prueba adicional de race-through con flancos de reloj de 0.50 ns."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import json
import sys

from bench import PRE
from evaluate import race, write_csv
from sim import batch


def stress(run):
    root = run/"reloj_500ps"
    root.mkdir()
    jobs = []
    for mode,cell in (("pre","DFF_MS"),("direct","DFF_DIRECT"),("post","DFF_MS_RC")):
        work = root/mode
        work.mkdir()
        physical = run/"fisico"
        netlist = (physical if mode=="post" else run)/f"{cell}.spice"
        nodes = json.loads((physical/"sondas_rc.json").read_text()) if mode=="post" else PRE
        for direction in ("rise","fall"):
            params = [(bit,delay) for bit in (0,1) for delay in (.05,.15,.30,1.0)]
            jobs.append((work/direction,cell,netlist,"race_"+direction,params,72,nodes,.50))
    with ThreadPoolExecutor(max_workers=4) as workers:
        list(workers.map(lambda args:batch(*args),jobs))
    rows=[]
    for folder,cell,_,_,_,_,nodes,_ in jobs:
        mode = folder.parent.name
        rows.extend(dict(mode=mode,**row) for row in race(folder,mode,nodes))
    write_csv(root/"resultados.csv",rows)
    print({mode:sum(row["pass_"] and row["mode"]==mode for row in rows)
           for mode in ("direct","pre","post")})


if __name__=="__main__":
    stress(Path(sys.argv[1]).resolve())
