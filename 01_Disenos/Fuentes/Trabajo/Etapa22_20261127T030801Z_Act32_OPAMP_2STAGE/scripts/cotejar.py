"""Cotejo de la corrida principal y la reproducción a partir de ambos manifiestos."""
import csv
import json
from pathlib import Path
import subprocess
import sys


main, replay = map(Path,sys.argv[1:])
assert main.resolve()!=replay.resolve()
for run in (main,replay):
    subprocess.run(["sha256sum","--quiet","-c","SHA256SUMS.txt"],cwd=run,check=True)
    validation=json.loads((run/"validacion_electrica.json").read_text())
    assert all(all(c.values()) for c in validation.values())
    assert "DRC_COUNT OPAMP_2STAGE 0" in (run/"fisico/magic.log").read_text()
    assert "DRC_COUNT GDS_OPAMP_2STAGE 0" in (run/"fisico/reimportado/magic.log").read_text()
    for path in ("fisico/OPAMP_2STAGE_lvs.out","fisico/reimportado/OPAMP_2STAGE_gds_lvs.out"):
        lvs=(run/path).read_text()
        assert "Circuits match uniquely." in lvs and "Cell pin lists are equivalent." in lvs
    assert "KLAYOUT_OK OPAMP_2STAGE" in (run/"fisico/klayout.log").read_text()

def metrics(run):
    with (run/"comparacion.csv").open() as file:
        return list(csv.DictReader(file))


def tolerance(name, value):
    if name.endswith("_db"):
        return .05
    if name=="pm_deg" or name=="seno_fase_deg":
        return .1
    if name.endswith("_pct"):
        return .1
    if name.endswith("_mv"):
        return 1.
    if name.endswith("_v_v"):
        return abs(value)*(1-10**(-.05/20))
    if name.endswith("_v"):
        return .001
    return max(abs(value)*.005,1e-12)


m1,m2=metrics(main),metrics(replay)
assert [m["Metrica"] for m in m1]==[m["Metrica"] for m in m2]
checks=[]
for x,y in zip(m1,m2):
    name=x["Metrica"]
    for mode in ("Pre","Post_RC"):
        a,b=float(x[mode]),float(y[mode])
        limit=tolerance(name.lower(),a)
        checks.append((mode,name,a,b,abs(b-a),limit,abs(b-a)<=limit))
with Path("COTEJO_REPRODUCCION.csv").open("w") as file:
    writer=csv.writer(file)
    writer.writerow(["Modelo","Medida","Principal","Reproduccion","Diferencia","Tolerancia","Cumple"])
    writer.writerows(checks)
g1,g2=(json.loads((r/"fisico/klayout.json").read_text()) for r in (main,replay))
assert g1["sha256_geometria"]==g2["sha256_geometria"]
r1,r2=(json.loads((r/"fisico/cotejo_rc.json").read_text()) for r in (main,replay))
for r in (r1,r2):
    assert r["mos"]==12 and r["mim"]==1 and r["resistores"]>0 and r["capacitores_parasitos"]>0
assert r1["puertos"]==r2["puertos"]
assert {k:v["model"] for k,v in r1["correspondencia"].items()} == {
    k:v["model"] for k,v in r2["correspondencia"].items()}
print("RC principal y reproducción",[(r["resistores"],r["capacitores_parasitos"]) for r in (r1,r2)])
assert all(row[-1] for row in checks)
print(f"REPRODUCCION_OK {len(checks)} medidas · DRC y LVS originales y reimportados · conectividad RC verificada en ambas corridas")
print("SHA-256 GDS principal y reproducción",g1["sha256_gds"],g2["sha256_gds"])
print("SHA-256 de la geometría",g1["sha256_geometria"])
