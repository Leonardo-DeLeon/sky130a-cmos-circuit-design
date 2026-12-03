"""Coteja de forma independiente los casos nominales y el cierre físico."""
import csv
import hashlib
import json
from pathlib import Path
import sys

main, replay, target = map(Path, sys.argv[1:4])
limits = json.loads(Path(__file__).with_name("criterios.json").read_text())["reproduccion"]
rows = []

def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def read(file):
    return json.loads(file.read_text())

def check(what, a, b, limit=0, rel=False):
    if a is None or b is None or isinstance(a, (str,bool)):
        ok = a == b
        delta = None
    else:
        delta = abs(b/a-1)*100 if rel else abs(b-a)
        ok = delta <= limit
    rows.append(dict(criterio=what,principal=a,reproduccion=b,diferencia=delta,tolerancia=limit,cumple=ok))

startup = ("A_constante","B_rampa","C_pos","C_neg")
for side in ("pre","post"):
    for case in startup:
        a,b = (read(r/side/case/"medidas.json") for r in (main,replay))
        base=f"{side}/{case}"
        check(f"{base} · régimen sostenido",a["oscilacion_sostenida"],b["oscilacion_sostenida"])
        if not a["oscilacion_sostenida"]:
            continue
        check(f"{base} · OUT útil",a["Vout_util"],b["Vout_util"])
        for key in ("frecuencia_MHz","periodo_ps"):
            check(f"{base} · {key}",a[key],b[key],limits["frecuencia_periodo_pct"],rel=True)
        for key in ("corriente_uA","potencia_uW","energia_fJ"):
            check(f"{base} · {key}",a[key],b[key],limits["consumo_pct"],rel=True)
        check(f"{base} · tpd",a["tpd_etapas_ps"],b["tpd_etapas_ps"],limits["retardos_y_flancos_abs_ps"])
        if case != "A_constante":
            check(f"{base} · tiempo de arranque",a["estable_desde_ns"],b["estable_desde_ns"],limits["arranque_b_c_abs_ns"])
        for name,x in a["señales"].items():
            y=b["señales"][name]
            for key in ("Vmin_V","Vmax_V","Vpp_V","duty_pct","tr_ps","tf_ps"):
                threshold = (limits["amplitud_abs_mV"]/1000 if key.startswith("V") else
                             limits["duty_abs_puntos_pct"] if key=="duty_pct" else limits["retardos_y_flancos_abs_ps"])
                check(f"{base}/{name} · {key}",x[key],y[key],threshold)
        da,db=(list(csv.DictReader((r/side/case/"retardos.csv").open())) for r in (main,replay))
        assert [(x["entrada"],x["salida"]) for x in da] == [(x["entrada"],x["salida"]) for x in db]
        for x,y in zip(da,db):
            for key in ("tPLH_ps","tPHL_ps"):
                av,bv = (float(v[key]) if v[key] else None for v in (x,y))
                check(f"{base} · {x['entrada']}→{x['salida']} · {key}",av,bv,limits["retardos_y_flancos_abs_ps"])

for folder, marker in (
    ("drc.log","DRC_COUNT RING5 0"),
    ("extraccion.log","DRC_COUNT RING5_FLAT 0"),
    ("reimportado/magic.log","DRC_COUNT GDS_RING5 0"),
    ("reimportado/magic.log","DRC_COUNT GDS_RING5_FLAT 0"),
    ("RING5_lvs.out","Final result: Circuits match uniquely."),
    ("reimportado/RING5_gds_lvs.out","Final result: Circuits match uniquely."),
    ("klayout.log","KLAYOUT_OK RING5"),
):
    outcome = [marker in (r/"fisico"/folder).read_text().splitlines() for r in (main,replay)]
    assert all(outcome),(folder,marker,outcome)
    check(marker,*outcome)
phys = [read(r/"fisico/cotejo_gds.json") for r in (main,replay)]
for key in ("mos","resistores","capacitores","gds_reimportado_topologia_y_propiedades"):
    check(f"Topología · {key}",*(x[key] for x in phys))
for key,a in phys[0]["capacitancia_agrupada_fF"].items():
    check(f"Acoplamiento {key} (fF)", a, phys[1]["capacitancia_agrupada_fF"][key],1e-6)
geometry=[read(r/"fisico/klayout.json")["sha256_geometria"] for r in (main,replay)]
check("Geometría y jerarquía KLayout",*geometry)
binary=[sha(r/"fisico/RING5.gds") for r in (main,replay)]

with target.with_suffix(".csv").open("w",newline="") as f:
    out = csv.DictWriter(f,fieldnames=list(rows[0]))
    out.writeheader()
    out.writerows(rows)
status=all(row["cumple"] for row in rows)
target.write_text(json.dumps(dict(cumple=status,cotejos=len(rows),principal=main.name,reproduccion=replay.name,
                                  GDS_SHA256=binary,GDS_identidad_binaria=binary[0]==binary[1],
                                  GDS_identidad_geometrica=geometry[0]==geometry[1]),indent=2)+"\n")
assert status,[row for row in rows if not row["cumple"]]
print(f"REPRODUCCION_OK · {len(rows)} cotejos · {target}")
