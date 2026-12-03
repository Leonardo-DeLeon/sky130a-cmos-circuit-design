"""Cotejo SPARSE/KLU con el mismo banco RC y biblioteca TT íntegra."""
from pathlib import Path
import csv
import sys

from evaluate import evaluate, write_csv
from simulate import simulate
from stimulus import Case

# Dos capturas de RESET, 0001, 0010, 0011, 0100 y dos causas de retención.
# Esta secuencia incluye cruce simultáneo de tres bits con la red RC íntegra.
rises = [24,50,76,102,128,154]
case = Case(rises,[rise+13 for rise in rises],[(68,0)],1,False,178,1,10)


def check(run):
    pre = run/"post"/"nominal"/"captura.csv"
    standard = list(csv.DictReader(pre.open()))
    folder = simulate(run,"post","cotejo_sparse",case,sparse=True,details=False,raw=False)
    assert evaluate(folder)["ok"]
    sparse = list(csv.DictReader((folder/"captura.csv").open()))
    rows = []
    for reference,candidate in zip(standard[1:],sparse[1:]):
        assert reference["observed"] == candidate["observed"]
        assert reference["qbar"] == candidate["qbar"]
        for bit in range(4):
            node=f"q{bit}"
            assert reference[node+"_crossings"]==candidate[node+"_crossings"]
            measured=(reference[node+"_delay_ns"],candidate[node+"_delay_ns"])
            if all(measured):
                a,b = map(float,measured)
                rows.append(dict(edge=reference["edge"],bit=bit,klu_ns=a,sparse_ns=b,
                                 delta_ps=1000*(b-a)))
    assert max(abs(row["delta_ps"]) for row in rows) <= 30
    write_csv(folder/"cotejo.csv",rows)


if __name__=="__main__":
    check(Path(sys.argv[1]).resolve())
