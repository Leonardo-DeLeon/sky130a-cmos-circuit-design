"""Tablas de condiciones equivalentes, estimación FO y convergencia."""
import csv
import json
from pathlib import Path

ROOT = Path.cwd()
CRITERIA = json.loads(Path(__file__).with_name("criterios.json").read_text())
pre, post = ({x["name"]:x for x in json.loads((ROOT / m / "resumen.json").read_text())}
             for m in ("pre","post"))

METRICS = (
    ("Frecuencia","MHz","frecuencia_MHz",None), ("Periodo medio","ps","periodo_ps",None),
    ("Periodo mínimo","ps","periodo_min_ps",None), ("Periodo máximo","ps","periodo_max_ps",None),
    ("Desviación estándar de periodos","ps","periodo_sigma_ps",None), ("Ciclos","ciclos","ciclos",None),
    ("Retardo medio del lazo","ps","tpd_etapas_ps",None), ("Corriente media","µA","corriente_uA",None),
    ("Potencia media","µW","potencia_uW",None), ("Energía por ciclo","fJ","energia_fJ",None),
    ("Arranque desde t=0","ns","estable_desde_ns",None),
    ("Arranque desde fin de estímulo","ns","establecimiento_tras_evento_ns",None),
    ("Mínimo OUT","V","Vmin_V","OUT"), ("Máximo OUT","V","Vmax_V","OUT"),
    ("Excursión OUT","V","Vpp_V","OUT"), ("Ciclo de trabajo OUT","%","duty_pct","OUT"),
    ("Subida OUT","ps","tr_ps","OUT"), ("Bajada OUT","ps","tf_ps","OUT"),
)

rows = []
for name in pre.keys() & post.keys():
    for label,unit,key,signal in METRICS:
        a,b = (d[name].get("señales",{}).get(signal,{}).get(key) if signal else d[name].get(key)
               for d in (pre,post))
        interpretable = a is not None and b is not None
        rows.append(dict(caso=name,parametro=label,unidad=unit,pre=a,post_RC=b,
                         delta=(b-a) if interpretable else None,
                         delta_pct=(b/a-1)*100 if interpretable and abs(a)>1e-15 else None))
with (ROOT/"comparacion_pre_post.csv").open("w",newline="") as f:
    writer = csv.DictWriter(f,fieldnames=list(rows[0]))
    writer.writeheader()
    writer.writerows(sorted(rows,key=lambda row: (row["caso"]!="C_pos", row["caso"])))

fo = {a["caso"]: a for a in csv.DictReader((ROOT/"pre/inversor.csv").open())}
fo1,fo4 = (float(fo[f"INV_FO{n}_slew_anillo"]["tpd_ps"]) for n in (1,4))
f_fo1 = 1e6/(2*5*fo1)
f_ponderada = 1e6/(2*(4*fo1+fo4))
fpre = pre["C_pos"]["frecuencia_MHz"]
fo_report = dict(tpd_FO1_ps=fo1,tpd_FO4_ps=fo4,
                 f_solo_FO1_MHz=f_fo1,f_ponderada_MHz=f_ponderada,f_sim_MHz=fpre,
                 error_solo_FO1_pct=(f_fo1/fpre-1)*100,error_ponderada_pct=(f_ponderada/fpre-1)*100)
(ROOT/"estimacion_fo.json").write_text(json.dumps(fo_report,indent=2)+"\n")

check = []
limit = CRITERIA["convergencia"]["error_frecuencia_max_pct"]
for mode, d in (("pre",pre), ("post",post)):
    for test, ref in (("C_fino","C_pos"),("C_tolerancia","C_fino"),("C_gear","C_tolerancia")):
        if test not in d:
            continue
        f_ref, f_test = d[ref]["frecuencia_MHz"], d[test]["frecuencia_MHz"]
        delta = (f_test/f_ref-1)*100
        ok = abs(delta) <= limit and d[test]["oscilacion_sostenida"] and d[test]["Vout_util"]
        check.append(dict(modelo=mode,caso=test,referencia=ref,f_ref_MHz=f_ref,f_caso_MHz=f_test,
                          delta_pct=delta,limite_pct=limit,cumple=ok))
if check:
    with (ROOT/"convergencia.csv").open("w",newline="") as f:
        writer = csv.DictWriter(f,fieldnames=list(check[0]))
        writer.writeheader()
        writer.writerows(check)
    assert all(row["cumple"] for row in check), check
print(json.dumps(dict(fo=fo_report,convergencia=check),indent=2))
