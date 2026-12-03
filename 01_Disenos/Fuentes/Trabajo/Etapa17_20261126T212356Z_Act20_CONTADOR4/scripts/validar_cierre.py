import csv
import hashlib
import json
from pathlib import Path
import sys

stage = Path(sys.argv[1]).resolve()
run = stage/"20261126T212356Z_principal"
rep = stage/"20261126T213552Z_reproduccion"

def rows(path):
    return list(csv.DictReader(path.read_text().splitlines()))

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

for case in (run,rep):
    for model in ("pre","post"):
        count = 46 if case == run else 18
        expect = json.loads((case/model/"nominal"/"resultado.json").read_text())
        assert expect["checked"]==count and expect["pass_count"]==count and expect["ok"]
        for name in ("arranque_fijo","arranque_rampa") if case == run else ("arranque_fijo",):
            startup=json.loads((case/model/name/"resultado.json").read_text())
            assert startup["ok"] and startup["second_reset_observed"]=="0000"
    physical=case/"fisico"
    assert len([line for line in (physical/"drc.log").read_text().splitlines()
                if line.startswith("DRC_COUNT ") and line.endswith(" 0")])==9
    assert "Final result: Circuits match uniquely." in (case/"CONTADOR4_lvs.out").read_text()
    rc=json.loads((physical/"conectividad_rc.json").read_text())
    assert rc["identical_after_resistance_collapse"] and rc["mos"]==394 and len(rc["ports"])==8
    assert rc["body"]=={"PMOS":197,"NMOS":197}
    kl=json.loads((physical/"CONTADOR4_klayout.json").read_text())
    assert kl["sha256"]==digest(physical/"CONTADOR4.gds")
    assert kl["cells"]["CONTADOR4"]["channels_mos"]==394 and len(kl["cells"]["CONTADOR4"]["ports"])==8
    assert len(kl["identical_geometry_layers"])==8 and (physical/kl["image"]).stat().st_size>0
seq=rows(run/"secuencia_comparada.csv")
assert len(seq)==47
assert [entry["expected"] for entry in seq[2:34]]==[f"{i%16:04b}" for i in range(1,33)]
assert all(entry["expected"]==entry["pre"]==entry["post"] for entry in seq[1:])
timings = rows(run/"comparacion_temporal.csv")
assert len(timings) >= 24
settle = next(row for row in timings if row["metric"]=="settle_ns")
assert float(settle["post_max_ns"]) <= 10
for domain in ("pre","post"):
    assert len(rows(run/domain/"dc"/"polarizacion.csv"))==16
    points=rows(run/domain/"barrido_pulsos.csv")
    assert len(points)==7
    assert sum(point["ok"]=="True" for point in points)==(7 if domain=="pre" else 3)
    aperture=rows(run/domain/"barrido_reset.csv")
    assert len(aperture)==10 and all(point["clean"]=="True" for point in aperture)
    for point in aperture:
        accepted_before=-1.5 if domain=="pre" else -3
        accept=float(point["offset_ns"])<=accepted_before
        assert point["effective"]==("nuevo" if accept else "anterior"),point
compare=json.loads((stage/"cotejo_reproduccion.json").read_text())
assert compare["fisico"]["drc"]==0 and compare["post"]["delta_max_ps"]<30
solver=rows(run/"post"/"cotejo_sparse"/"cotejo.csv")
assert len(solver)==7 and max(abs(float(point["delta_ps"])) for point in solver)<30
assert digest(Path("@PERFIL_HISTORICO@/.local/bin/compuertas"))=="0b0e56942148b252b3dca0e55f63e39fca03e067c6a0cc116692214b389f7962"
for artifact in (stage/"INFORME.md",stage/"MATRIZ.md",stage/"INCIDENCIAS.md",
                 run/"pre"/"secuencia_pre.svg",run/"post"/"secuencia_post.svg",
                 run/"vistas_xschem"/"CONTADOR4.svg",run/"vistas_xschem"/"TB_CONTADOR4.svg"):
    assert artifact.stat().st_size>0
print("""Actividad 20 · CONTADOR4
Nominal pre-layout 46/46 · nominal RC 46/46 · dos vueltas y reinicios verificados
Puntos DC, arranque, margen de asentamiento, malla de pulsos y malla RESET verificados
DRC 0 en nueve celdas · extracción 394 MOS y ocho puertos · LVS coincidencia única
KLayout coincide con GDSII principal e independiente y geometría del JK verificado
Reproducción esencial 18/18 por modelo · concordancia del cotejo SPARSE/KLU comprobada
SHA-256 de compuertas coincide con el registro de restauración""")
