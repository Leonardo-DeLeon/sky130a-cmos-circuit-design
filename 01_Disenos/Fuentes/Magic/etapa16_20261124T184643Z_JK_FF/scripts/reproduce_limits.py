"""Repite a cada lado de los límites con un netlist generado de forma independiente."""
import argparse
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
import json
from pathlib import Path

from bench import PRE, timing
from evaluate import csv_save, timing_rows
from sim import OFFSETS, simulate_batch


def reproduce(main, run, mode, kinds, workers):
    nodes=lambda baseline: PRE if mode=="pre" else json.loads(
        (baseline/"fisico"/"sondas_rc.json").read_text())
    source=main/mode/"temporal_klu"
    original = defaultdict(list)
    for kind in kinds:
        for folder in sorted(source.glob(kind+"_*/")):
            for row in timing_rows(folder,nodes(main)["d"]):
                original[(kind,row["pin"],row["target"])].append(row)
    netlist=run/"JK_FF.spice" if mode=="pre" else run/"fisico"/"JK_FF_RC.spice"
    cell="JK_FF" if mode=="pre" else "JK_FF_RC"
    expected=sum(4 if kind in ("setup","hold") else 2 for kind in kinds)
    assert len(original)==expected,(kinds,len(original),expected)
    out=run/mode/"limites_independientes"
    out.mkdir(exist_ok=True)
    with ThreadPoolExecutor(max_workers=workers) as pool:
        futures=[]
        for (kind,pin,target),samples in sorted(original.items()):
            samples.sort(key=lambda row:row["offset_ns"])
            assert len(samples)==len(OFFSETS[kind])
            cut=max(i for i,row in enumerate(samples) if not row["pasa"])
            assert samples[cut+1]["pasa"]
            bank={}
            for index,row in enumerate(samples[cut:cut+2]):
                offset=row["offset_ns"]
                signals,initial,_,time=timing(kind,pin,target,offset)
                bank[f"c{index:02}"] = signals, dict(kind=kind,pin=pin,target=target,
                     initial=initial,offset_ns=offset,input_time_ns=time,esperado=row["pasa"])
            folder=out/f"{kind}_{pin}_{target}"
            futures.append(pool.submit(simulate_batch,folder,cell,netlist,
                           {"d":nodes(run)["d"]},bank,74,False,.020,True,True))
        for future in futures:
            future.result()
    samples=[]
    for folder in sorted(p for p in out.iterdir() if p.is_dir() and (p/"ondas.tsv.gz").is_file()):
        rows=timing_rows(folder,nodes(run)["d"])
        for row in rows:
            assert row["pasa"]==row["esperado"],(run,mode,row)
        samples.extend(rows)
    csv_save(run/mode/"limites_independientes.csv",samples)
    print(mode,"puntos reproducidos junto a los límites",len(samples))


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("main",type=Path)
    parser.add_argument("run",type=Path)
    parser.add_argument("mode",choices=("pre","post"))
    parser.add_argument("kinds",choices=tuple(OFFSETS),nargs="+")
    parser.add_argument("--workers",type=int,default=4)
    args=parser.parse_args()
    reproduce(args.main.resolve(),args.run.resolve(),args.mode,args.kinds,args.workers)
