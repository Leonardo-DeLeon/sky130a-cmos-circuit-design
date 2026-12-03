"""Puntos de operación con cuatro combinaciones de D y CLK en DC."""
from itertools import product
from pathlib import Path
import json
import re
import subprocess
import sys

from bench import MODELS, PRE, VDD, netlist_ports
from evaluate import LOW, HIGH, valid
from sim import ENV


def run_dc(run,mode):
    post = mode=="post"
    physical=run/"fisico"
    cell="DFF_MS_RC" if post else "DFF_MS"
    netlist=(physical if post else run)/f"{cell}.spice"
    netlist_ports(netlist,cell)
    probes=json.loads((physical/"sondas_rc.json").read_text()) if post else PRE
    dest=run/mode/"dc"
    dest.mkdir()
    lines=["Puntos de operacion DFF_MS", f'.include "{netlist.resolve()}"',
           f".lib {MODELS} tt", ".temp 27", ".options reltol=1e-5 abstol=1e-13 vntol=1e-7", "VVDD VDD 0 1.8"]
    meta=[]
    for clk,bit in product((0,1),repeat=2):
        key=f"c{clk}{bit}"
        lines += [f"Vd{key} d_{key} 0 {bit*VDD:g}", f"Vc{key} clk_{key} 0 {clk*VDD:g}",
                  f"x{key} d_{key} clk_{key} q_{key} qb_{key} VDD 0 {cell}",
                  f"Cq{key} q_{key} 0 10f", f"Cb{key} qb_{key} 0 10f"]
        vec=dict(q=f"q_{key}",qb=f"qb_{key}",**{n:f"x{key}.{label}" for n,label in probes.items()})
        meta.append((clk,bit,{k:f"v({v.lower()})" for k,v in vec.items()}))
    saves=" ".join(key for _,_,data in meta for key in data.values())
    lines.extend((".control","set wr_singlescale","set wr_vecnames","set numdgt=13",f"save {saves}",
                  "op",f"wrdata op.tsv {saves}","quit",".endc",".end"))
    (dest/"TB_DC.spice").write_text("\n".join(lines)+"\n")
    with (dest/"ngspice.log").open("w") as log:
        proc=subprocess.run(["/usr/local/bin/ngspice","-n","-b","TB_DC.spice"],cwd=dest,env=ENV,
                            stdout=log,stderr=subprocess.STDOUT)
    (dest/"exit.txt").write_text(f"{proc.returncode}\n")
    assert proc.returncode==0 and not re.search(r"(?im)^\s*(error|fatal)",(dest/"ngspice.log").read_text())
    vector,row=(line.split()[1:] for line in (dest/"op.tsv").read_text().strip().splitlines())
    values=dict(zip(vector,map(float,row)))
    results=[]
    for clk,bit,names in meta:
        data={n:values[v] for n,v in names.items()}
        qm=(data["qm"],data["qmb"])
        q=(data["q"],data["qb"])
        assert valid((data["em"],data["es"]),1-clk)
        if clk == 0:
            assert valid(qm,bit)
            assert valid((data["sm"],data["rm"]),bit)
            assert max(data["ss"],data["rs"]) <= LOW
        else:
            assert max(data["sm"],data["rm"]) <= LOW
            captured=next((i for i in (0,1) if valid(qm,i)),None)
            if captured is not None:
                assert valid(q,captured)
        results.append(dict(clk=clk,d=bit,voltage=data))
    (dest/"resultados.json").write_text(json.dumps(results,indent=2)+"\n")
    print(run.name,mode,"DC",len(results))


if __name__=="__main__":
    for run in map(Path,sys.argv[1:]):
        for mode in ("pre","post"):
            run_dc(run.resolve(),mode)
