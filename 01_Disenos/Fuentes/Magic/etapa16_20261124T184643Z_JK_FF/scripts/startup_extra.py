"""Repite la condición de arranque indeterminado observada en SPARSE."""
from pathlib import Path
from sys import argv
import gzip
import json
import shutil
import subprocess

from bench import PRE, pwl
from evaluate import Wave, csv_save
from sim import ENV, simulate_batch


def analyze(folder,key,second,probes):
    w=Wave(folder)
    signals=w.choose(key,probes)
    def pair_at(t):
        index=w.window(t,t+.05).start
        return signals["q"][index],signals["qbar"][index]
    q,qbar=pair_at(13.8 if second==31 else 23.8)
    q1,qbar1=pair_at(19 if second==31 else 36)
    q2,qbar2=pair_at(second+2 if second==31 else second+10)
    assert w.pair(signals,1,second+2,33.8) if second==31 else w.pair(signals,1,second+10,79)
    return dict(q_previo_v=q,qbar_previo_v=qbar,q_primer_flanco_v=q1,qbar_primer_flanco_v=qbar1,
                q_segundo_flanco_v=q2,qbar_segundo_flanco_v=qbar2,
                cruce_q_primero=len(w.crossings(signals["q"],14 if second==31 else 24,
                                              second)),
                cruce_q_segundo=len(w.crossings(signals["q"],second,second+2 if second==31 else second+10)))


def run(root):
    pre=root/"pre"/"arranque_indeterminado_sparse"
    pre.mkdir()
    original=root/"intentos"/"pre_sparse_interrumpido"/"setup_k_0_16"/"TB.spice"
    lines=original.read_text().splitlines()
    count=0
    for i,line in enumerate(lines):
        if line.startswith("Vclkc19 "):
            lines[i]="Vclkc19 clk_c19 0 "+pwl(0,((14,1),(28,0),(31,1),(43,0),(52,1),(68,0)))
            count+=1
    assert count==1
    bank=pre/"TB.spice"
    bank.write_text("\n".join(lines)+"\n")
    with (pre/"ngspice.log").open("w") as log:
        result=subprocess.run(["/usr/local/bin/ngspice","-n","-b",bank.name],cwd=pre,
                               env=ENV,stdout=log,stderr=subprocess.STDOUT)
    (pre/"exit.txt").write_text(f"{result.returncode}\n")
    assert result.returncode==0
    raw=pre/"ondas.tsv"
    with raw.open("rb") as source,gzip.open(pre/"ondas.tsv.gz","wb") as target:
        shutil.copyfileobj(source,target)
    raw.unlink()
    initial=analyze(pre,"c19",31,{"d":"d_jk"})
    assert .54<initial["q_previo_v"]<1.26 and .54<initial["qbar_previo_v"]<1.26,initial
    csv_save(pre/"captura.csv",[dict(modelo="pre",**initial)])

    post=root/"post"/"arranque_toggle_set"
    nodes=json.loads((root/"fisico"/"sondas_rc.json").read_text())
    signals=dict(j=(1,()),k=(1,((8,0),)),clk=(0,((24,1),(39,0),(57,1),(72,0))))
    simulate_batch(post,"JK_FF_RC",root/"fisico"/"JK_FF_RC.spice",nodes,
                   {"jk":(signals,{})},81,False,.005,False,True)
    observed=analyze(post,"jk",57,nodes)
    csv_save(post/"captura.csv",[dict(modelo="post",**observed)])
    print({"pre":initial,"post":observed})


if __name__=="__main__":
    run(Path(argv[1]).resolve())
