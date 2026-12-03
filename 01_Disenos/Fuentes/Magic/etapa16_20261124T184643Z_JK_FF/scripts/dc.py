"""Comprueba la polarización, fases estáticas y ecuación siguiente en .op."""
from argparse import ArgumentParser
from itertools import product
import json
from pathlib import Path
import subprocess

from bench import PRE, deck
from evaluate import HI, LO, csv_save, next_bit
from sim import ENV


def level(value):
    if value <= LO:
        return 0
    if value >= HI:
        return 1
    return None


def run_op(run,mode,selected):
    out=run/mode/"dc"
    out.mkdir()
    cell="JK_FF" if mode=="pre" else "JK_FF_RC"
    reference=run/"JK_FF.spice" if mode=="pre" else run/"fisico"/"JK_FF_RC.spice"
    nodes=PRE if mode=="pre" else json.loads((run/"fisico"/"sondas_rc.json").read_text())
    probes={name:nodes[name] for name in ("d","em","es","qm")}
    cases={f"p{j}{k}{clk}":{name:(value,()) for name,value in zip(("j","k","clk"),(j,k,clk))}
           for j,k,clk in product((0,1),repeat=3)}
    bank=out/"TB_DC.spice"
    deck(bank,cell,reference,cases,1,probes,klu=True,selected_models=selected)
    bank.write_text(bank.read_text().replace("tran 0.005n 1n 0 0.005n","op").replace("ondas.tsv","op.tsv"))
    cmd=["/usr/local/bin/ngspice","-n","-b",bank.name]
    with (out/"ngspice.log").open("w") as log:
        status=subprocess.run(cmd,cwd=out,env=ENV,stdout=log,stderr=subprocess.STDOUT).returncode
    (out/"exit.txt").write_text(f"{status}\n")
    assert status==0 and (out/"op.tsv").is_file(), (run,mode)
    header,raw=(out/"op.tsv").read_text().splitlines()
    voltages=dict(zip(header.lower().split(),map(float,raw.split())))
    rows=[]
    for key,signals in cases.items():
        j,k,clk=(signals[pin][0] for pin in ("j","k","clk"))
        v={name:voltages[f"v({node}_{key})"] for name,node in (("q","q"),("qb","qb"))}
        v.update({name:voltages[f"v(x{key}.{node})"] for name,node in probes.items()})
        logic={pin:level(value) for pin,value in v.items()}
        assert (logic["em"],logic["es"])==(1-clk,clk),(mode,key,logic)
        stable_q=logic["q"] is not None and logic["qb"]==1-logic["q"]
        if stable_q:
            assert logic["d"]==int(next_bit(j,k,logic["q"])), (mode,key,logic)
            if not clk or logic["qm"] is not None:
                assert logic["qm"]==(logic["q"] if clk else logic["d"]), (mode,key,logic)
        rows.append(dict(j=j,k=k,clk=clk,estado_logico_definido=stable_q,
                         maestro_definido=logic["qm"] is not None,
                         **{pin+"_v":value for pin,value in v.items()}))
    csv_save(out/"polarizacion.csv",rows)
    print(mode,"puntos OP",len(rows))


if __name__=="__main__":
    parser=ArgumentParser()
    parser.add_argument("run",type=Path)
    parser.add_argument("mode",choices=("pre","post"))
    parser.add_argument("--selected-models",action="store_true")
    args=parser.parse_args()
    run_op(args.run,args.mode,args.selected_models)
