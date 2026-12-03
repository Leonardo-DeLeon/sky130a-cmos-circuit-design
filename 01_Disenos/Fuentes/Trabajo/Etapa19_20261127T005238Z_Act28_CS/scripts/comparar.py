"""Compara resultados pre/post y coteja la corrida independiente."""
import csv
import json
import sys
from pathlib import Path

from medicion_etapa18 import csv_write

TOPS = ("CS_AMP", "CS_TRIODE_LOAD")
METRICS = {
    "vin_Q_V": ("Vin en Q", "V", 1),
    "vout_Q_V": ("Vout en Q", "V", 1),
    "vload_Q_V": ("Polarización de carga", "V", 1),
    "idd_A": ("Corriente estática", "µA", 1e6),
    "potencia_W": ("Potencia estática", "µW", 1e6),
    "n_id": ("Corriente NMOS", "µA", 1e6),
    "p_id": ("Corriente PMOS", "µA", 1e6),
    "n_gm": ("gm NMOS", "µS", 1e6),
    "p_gm": ("gm PMOS", "µS", 1e6),
    "n_gds": ("gds NMOS", "µS", 1e6),
    "p_gds": ("gds PMOS", "µS", 1e6),
    "n_margen_sat_V": ("Margen de saturación NMOS en Q", "V", 1),
    "p_margen_sat_V": ("Margen Vsd−Vdsat PMOS en Q", "V", 1),
    "av_dc_V_V": ("Ganancia diferencial en Q", "V/V", 1),
    "av_gm_gds_V_V": ("Ganancia aproximada por gm y gds", "V/V", 1),
    "av_bf_V_V": ("Ganancia AC en baja frecuencia", "V/V", 1),
    "av_bf_dB": ("Magnitud en baja frecuencia", "dB", 1),
    "fase_ac_ftr_deg": ("Fase AC a 1 MHz con 10 fF", "°", 1),
    "f3dB_Hz": ("Ancho de banda con 10 fF", "MHz", 1e-6),
    "rout_gds_ohm": ("Resistencia de salida calculada", "kΩ", 1e-3),
    "rout_ac_ohm": ("Resistencia de salida AC", "kΩ", 1e-3),
    "vin_max_ganancia_V": ("Vin en pico global de ganancia", "V", 1),
    "ganancia_max_V_V": ("Pico global de ganancia", "V/V", 1),
    "vin_max_ganancia_util_V": ("Vin en máximo de ganancia útil", "V", 1),
    "ganancia_max_util_V_V": ("Máxima ganancia dentro de región útil", "V/V", 1),
    "vin_centro_V": ("Vin al centro de excursión útil", "V", 1),
    "region_util_min_V": ("Mínimo Vin útil", "V", 1),
    "region_util_max_V": ("Máximo Vin útil", "V", 1),
    "vout_util_min_V": ("Mínimo Vout útil", "V", 1),
    "vout_util_max_V": ("Máximo Vout útil", "V", 1),
    "p_margen_triodo_min_V": ("Mínimo margen de triodo en intervalo útil", "V", 1),
    "max_amplitud_lineal_mV": ("Mayor amplitud pico conforme", "mV", 1),
    "primer_fallo_mV": ("Primer fallo de amplitud pico", "mV", 1),
    "excursion_lineal_pp_V": ("Excursión útil medida", "Vpp", 1),
    "thd_max_lineal_pct": ("THD a mayor amplitud conforme", "%", 1),
    "thd_1mV_pct": ("THD a 1 mV pico", "%", 1),
    "thd_50mV_pct": ("THD a 50 mV pico", "%", 1),
}


def read_csv(file):
    with file.open(newline="") as handle:
        return list(csv.DictReader(handle))


def build_tables(run):
    pre, post = [json.loads((run / model / "resumen.json").read_text()) for model in ("pre", "post")]
    metrics = []
    for key, (label, unit, scale) in METRICS.items():
        if pre.get(key) is None:
            continue
        a, b = pre[key]*scale, post[key]*scale
        metrics.append({"parametro": label, "unidad": unit, "pre": a, "post_RC": b, "post_menos_pre": b-a})
    csv_write(run/"comparacion_analogica.csv", metrics)

    a, b = [read_csv(run/model/"ac_medidas.csv") for model in ("pre", "post")]
    rows = []
    for left, right in zip(a,b):
        assert left["carga_fF"] == right["carga_fF"]
        f_pre, f_post = [float(row["f3dB_Hz"])/1e6 for row in (left,right)]
        rows.append(dict(carga_fF=left["carga_fF"], ancho_pre_MHz=f_pre, ancho_post_MHz=f_post,
                         delta_pct=100*(f_post/f_pre-1)))
    csv_write(run/"comparacion_cargas.csv", rows)

    a, b = [read_csv(run/model/"transitorio_medidas.csv") for model in ("pre","post")]
    rows = []
    for left,right in zip(a,b):
        assert left["amplitud_mV"] == right["amplitud_mV"]
        rows.append({"amplitud_pico_mV": left["amplitud_mV"],
                     **{f"{key}_{name}": row[key] for name,row in (("pre",left),("post",right))
                        for key in ("ganancia_fundamental_V_V", "fase_deg", "thd_2_a_10_pct",
                                    "vout_pp_V", "lineal_y_en_region")}})
    csv_write(run/"comparacion_transitorio.csv", rows)


def cotejar(main, replay):
    report = {"principal": str(main), "reproduccion": str(replay), "variantes": {}}
    for top in TOPS:
        a,b = main/top,replay/top
        tables = {}
        files = {}
        criteria = {}
        for path in sorted([*a.glob("*.csv"), *a.glob("pre/*.csv"), *a.glob("post/*.csv")]):
            key = path.relative_to(a)
            left,right = read_csv(path),read_csv(b/key)
            tables[str(key)] = dict(filas=len(left), exacta=left==right)
        blobs = [f"{top}.spice", f"{top}_TEST.spice", f"fisico/{top}_lvs.spice", f"fisico/{top}_RC.spice",
                 f"fisico/{top}.gds", f"fisico/reimportado/{top}_gds_lvs.spice", "fisico/conectividad_rc.json",
                 "pre/resumen.json", "post/resumen.json", "post/repolarizacion.json"]
        for key in blobs:
            files[key] = (a/key).read_bytes() == (b/key).read_bytes()
        layout = f"fisico/{top}.mag"
        def geometry(path):
            return [line for line in path.read_text().splitlines() if not line.startswith("timestamp ")]
        files[layout] = geometry(a/layout)==geometry(b/layout)
        for directory in (a,b):
            criteria[directory.parent.name] = (
                f"DRC_COUNT {top} 0" in (directory/"fisico/magic.log").read_text() and
                f"DRC_COUNT GDS_{top} 0" in (directory/"fisico/reimportado/magic.log").read_text() and
                all("Final result: Circuits match uniquely." in file.read_text()
                    and "Property errors were found" not in file.read_text()
                    for file in (directory/f"fisico/{top}_lvs.out", directory/f"fisico/reimportado/{top}_gds_lvs.out"))
            )
        report["variantes"][top] = dict(tablas=tables, archivos=files, cierre_fisico=criteria,
                                       coincide=all(files.values()) and all(criteria.values()) and
                                       all(row["exacta"] for row in tables.values()))
    report["coincide"] = all(row["coincide"] for row in report["variantes"].values())
    (main.parent/"cotejo_reproduccion.json").write_text(json.dumps(report, indent=2)+"\n")
    assert report["coincide"], "Corridas con diferencias"


if __name__ == "__main__":
    if len(sys.argv) == 1:
        build_tables(Path.cwd())
    else:
        cotejar(*(Path(arg).resolve() for arg in sys.argv[1:]))
