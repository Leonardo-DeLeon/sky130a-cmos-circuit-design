"""Comprueba fases y excitación DC e identifica polarizaciones indeterminadas."""
from itertools import product
import json
import os
from pathlib import Path
import subprocess
import sys

from evaluate import VLO, VHI, write_csv
from simulate import probes
from stimulus import LIB, OPTIONS


def level(voltage):
    return 0 if voltage <= VLO else 1 if voltage >= VHI else None


def check(run, mode):
    area = run/mode/"dc"
    area.mkdir(parents=True)
    model = run/"CONTADOR4.spice" if mode == "pre" else run/"fisico"/"CONTADOR4_RC.spice"
    top = "CONTADOR4" if mode == "pre" else "CONTADOR4_RC"
    nodes = probes(run, mode)
    nodes = {name: f"xdut.{node}" for name,node in nodes.items()
             if name not in ("k0","t1") and not name.startswith(("clk","sm","rm","ss","rs"))}
    nodes.update(k0="vdd", **{f"q{bit}":f"q{bit}" for bit in range(4)})
    vectors = " ".join(f"v({node})" for node in dict.fromkeys(nodes.values()))
    states = list(product((0,1), repeat=2))
    deck = ["Polarización DC de CONTADOR4", f'.include "{model}"',f'.lib "{LIB}" tt',
            ".temp 27",OPTIONS,"VVDD VDD 0 1.8","VCLK CLK 0 0","VRST RST 0 0",
            f"XDUT CLK RST Q0 Q1 Q2 Q3 VDD 0 {top}",
            *(f"CQ{bit} Q{bit} 0 10f" for bit in range(4)), ".save "+vectors,
            ".control","set noaskquit","set wr_singlescale","set wr_vecnames","set numdgt=13"]
    for clk, rst in states:
        deck.extend((f"alter VCLK {clk*1.8}", f"alter VRST {rst*1.8}", "op",
                     f"wrdata op_{clk}{rst}.tsv {vectors}"))
    deck.extend(("quit",".endc",".end"))
    (area/"TB_DC.spice").write_text("\n".join(deck)+"\n")
    environment = dict(os.environ, PDK_ROOT="/usr/local/share/pdk", PDK="sky130A",
                       OMP_NUM_THREADS="1", OMP_THREAD_LIMIT="1")
    with (area/"ngspice.log").open("w") as log:
        status = subprocess.run(["/usr/local/bin/ngspice","-n","-b","TB_DC.spice"],
                                cwd=area,env=environment,stdout=log,stderr=subprocess.STDOUT).returncode
    (area/"exit.txt").write_text(f"{status}\n")
    assert status==0
    rows = []
    for clk,rst in states:
        headings, readings = (area/f"op_{clk}{rst}.tsv").read_text().splitlines()
        values = dict(zip(headings.lower().split()[1:], map(float,readings.split()[1:])))
        volts = {key: values[f"v({node})"] for key,node in nodes.items()}
        logic = {key: level(value) for key,value in volts.items()}
        assert logic["nrst"]==1-rst,(mode,clk,rst,logic)
        t = 1
        for bit in range(4):
            assert (logic[f"em{bit}"],logic[f"es{bit}"])==(1-clk,clk),(mode,clk,rst,bit)
            if t is not None:
                assert (logic[f"j{bit}"],logic[f"k{bit}"]) == ((1-rst)&t,rst|t),(mode,clk,rst,logic)
            elif rst:
                assert (logic[f"j{bit}"],logic[f"k{bit}"]) == (0,1)
            q,qb = logic[f"q{bit}"],logic[f"qb{bit}"]
            d,j,k = (logic[f"{pin}{bit}"] for pin in ("d","j","k"))
            resolved = q is not None and qb == 1-q
            if resolved and j is not None and k is not None:
                assert d == ((j & qb) | ((1-k) & q)), (mode,clk,rst,bit,volts)
            rows.append(dict(clk=clk,rst=rst,bit=bit,t_expected=t,q_pair_resolved=resolved,
                             **{pin+"_v":volts[f"{pin}{bit}"] for pin in
                                ("q","qb","j","k","d","em","es","qm")}))
            t = 0 if t == 0 or q == 0 else q if t == 1 else None
    write_csv(area/"polarizacion.csv",rows)
    print(f"{mode}: {len(rows)} puntos OP por bit")


if __name__=="__main__":
    check(Path(sys.argv[1]).resolve(),sys.argv[2])
