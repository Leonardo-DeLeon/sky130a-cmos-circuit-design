"""Mide las dos polaridades de ambas rutas externas y prueba un HIGH de 65 ns."""
from argparse import ArgumentParser
from concurrent.futures import ThreadPoolExecutor
import json
from pathlib import Path

from bench import PRE
from evaluate import Wave, csv_save
from sim import simulate_batch


def check(run, mode):
    out=run/mode
    out.mkdir(exist_ok=True)
    cell="JK_FF" if mode=="pre" else "JK_FF_RC"
    netlist=run/"JK_FF.spice" if mode=="pre" else run/"fisico"/"JK_FF_RC.spice"
    nodes=PRE if mode=="pre" else json.loads((run/"fisico"/"sondas_rc.json").read_text())
    clocks=(0,((20,1),))
    paths={
        "jx": (dict(j=(0,((40,1),(60,0))),k=(1,()),clk=clocks),{}),
        "kx": (dict(j=(1,((34,0),)),k=(0,((40,1),(60,0))),clk=clocks),{}),
    }
    toggle={"tx": (dict(j=(0,((33,1),)),k=(1,()),clk=(0,(
        (20,1),(34,0),(55,1),(120,0),(145,1),(210,0),(235,1),(300,0)))),{})}
    with ThreadPoolExecutor(max_workers=2) as pool:
        futures = []
        for name,cases,stop,step in (("rutas_jk",paths,76,.010),("toggle_largo",toggle,323,.050)):
            folder = out/name
            if not (folder/"ondas.tsv.gz").is_file():
                futures.append(pool.submit(simulate_batch,folder,cell,netlist,nodes,cases,stop,False,step,True))
        for future in futures:
            future.result()
    wave=Wave(out/"rutas_jk")
    rows=[]
    for pin,target in (("j",0),("k",1)):
        signals=wave.choose(pin+"x",nodes)
        assert wave.pair(signals,target,30,75.5)
        for t,direction in ((40,1),(60,0)):
            start, = [when for when,d in wave.crossings(signals[pin],t-.1,t+.1) if d==direction]
            end, = [when for when,d in wave.crossings(signals["d"],t,t+11)
                    if d == (direction if pin=="j" else 1-direction)]
            for name in ("q","qbar"):
                assert not wave.crossings(signals[name],t,t+14),(mode,pin,name,t)
            rows.append(dict(entrada=pin.upper(),entrada_sentido="subida" if direction else "bajada",
                origen_ns=start,llegada_ns=end,retardo_ns=end-start))
    csv_save(out/"retardos_jk.csv",rows)
    wave=Wave(out/"toggle_largo")
    signals=wave.choose("tx",nodes)
    assert wave.pair(signals,0,31,54.9)
    rows=[]
    for rise,fall,end,target in ((55,120,144.95,1),(145,210,234.95,0),(235,300,322.95,1)):
        result=wave.capture(signals,1-target,target,rise,end)
        assert result["pasa"],(mode,rise,result)
        rows.append(dict(clk_ns=rise,caida_ns=fall,bit=target,**result))
    csv_save(out/"toggle_65ns.csv",rows)


if __name__=="__main__":
    parser=ArgumentParser()
    parser.add_argument("run",type=Path)
    parser.add_argument("mode",choices=("pre","post"))
    args=parser.parse_args()
    check(args.run,args.mode)
