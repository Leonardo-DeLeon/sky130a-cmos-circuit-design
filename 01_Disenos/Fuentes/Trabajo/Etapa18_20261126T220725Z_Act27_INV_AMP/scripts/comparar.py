"""Genera tablas de diferencias pre/layout RC y coteja una reproducción, si se indica."""
import csv
import json
import sys
from pathlib import Path

from caracterizar import csv_write


METRICS = {
    "vin_Q_V": ("Vin de polarización", "V", 1),
    "vout_Q_V": ("Vout de polarización", "V", 1),
    "vin_igual_vout_V": ("Vin en el cruce Vin=Vout", "V", 1),
    "ganancia_cruce_V_V": ("Ganancia DC en el cruce", "V/V", 1),
    "vin_max_ganancia_V": ("Vin de máxima ganancia", "V", 1),
    "vout_max_ganancia_V": ("Vout de máxima ganancia", "V", 1),
    "ganancia_max_V_V": ("Ganancia diferencial máxima", "V/V", 1),
    "av_dc_V_V": ("Ganancia diferencial en Q", "V/V", 1),
    "av_gm_gds_V_V": ("Estimación por gm/gds en Q", "V/V", 1),
    "av_bf_V_V": ("Ganancia AC de baja frecuencia en Q", "V/V", 1),
    "av_bf_dB": ("Magnitud AC de baja frecuencia en Q", "dB", 1),
    "fase_ac_ftr_deg": ("Fase AC a 1 MHz", "°", 1),
    "n_gm": ("gm NMOS", "µS", 1e6),
    "p_gm": ("gm PMOS", "µS", 1e6),
    "n_gds": ("gds NMOS", "µS", 1e6),
    "p_gds": ("gds PMOS", "µS", 1e6),
    "rout_gds_ohm": ("Resistencia de salida estimada por gds", "kΩ", 1e-3),
    "rout_ac_ohm": ("Resistencia de salida medida a 1 kHz", "kΩ", 1e-3),
    "f3dB_Hz": ("Frecuencia de corte y ancho de banda", "MHz", 1e-6),
    "idd_A": ("Consumo estático", "µA", 1e6),
    "potencia_W": ("Potencia estática", "µW", 1e6),
    "region_util_min_V": ("Mínimo de la región útil DC", "V", 1),
    "region_util_max_V": ("Máximo de la región útil DC", "V", 1),
    "thd_1mV_pct": ("THD a 1 mV pico", "%", 1),
    "thd_50mV_pct": ("THD a 50 mV pico", "%", 1),
    "max_amplitud_lineal_mV": ("Mayor amplitud lineal ensayada", "mV pico", 1),
    "primera_amplitud_fuera_criterio_mV": ("Primera amplitud fuera de criterio", "mV pico", 1),
}


def read_csv(file):
    with file.open(newline="") as handle:
        return list(csv.DictReader(handle))


def compare_table(run):
    pre, post = (json.loads((run / model / "resumen.json").read_text()) for model in ("pre", "post"))
    rows = []
    for key, (label, unit, scale) in METRICS.items():
        a, b = pre[key] * scale, post[key] * scale
        rows.append({"parametro": label, "unidad": unit, "pre": a, "post_RC": b, "post_menos_pre": b - a})
    csv_write(run / "comparacion_analogica.csv", rows)

    tables = [read_csv(run / model / "ac_medidas.csv") for model in ("pre", "post")]
    rows = []
    for a, b in zip(*tables):
        assert a["carga_fF"] == b["carga_fF"]
        fa, fb = (float(row["f3dB_Hz"]) for row in (a, b))
        rows.append({"carga_fF": int(a["carga_fF"]), "f3dB_pre_MHz": fa * 1e-6,
                     "f3dB_post_RC_MHz": fb * 1e-6, "delta_f3dB_pct": 100 * (fb / fa - 1),
                     "delta_av_bf_dB": float(b["av_bf_dB"]) - float(a["av_bf_dB"])})
    csv_write(run / "comparacion_cargas.csv", rows)

    tables = [read_csv(run / model / "transitorio_medidas.csv") for model in ("pre", "post")]
    rows = []
    for a, b in zip(*tables):
        assert a["amplitud_mV"] == b["amplitud_mV"]
        gpre, gpost = (float(row["ganancia_fundamental_V_V"]) for row in (a, b))
        tpre, tpost = (float(row["thd_2_a_10_pct"]) for row in (a, b))
        rows.append({"amplitud_pico_mV": a["amplitud_mV"], "ganancia_pre_V_V": gpre,
                     "ganancia_post_RC_V_V": gpost, "delta_ganancia_V_V": gpost - gpre,
                     "thd_pre_pct": tpre, "thd_post_RC_pct": tpost, "delta_thd_pp": tpost - tpre,
                     "lineal_pre": a["lineal"], "lineal_post_RC": b["lineal"]})
    csv_write(run / "comparacion_transitorio.csv", rows)


def compare_replay(main, replay):
    report = {"principal": str(main), "reproduccion": str(replay), "tablas": {}, "archivos": {}}
    for name in ("inver.spice", "TB_INV_AMP.spice", "fisico/INV_lvs.spice", "fisico/INV_RC.spice",
                 "fisico/gds_reimportado/INV_gds_lvs.spice", "fisico/INV.gds", "fisico/INV.mag"):
        report["archivos"][name] = (main / name).read_bytes() == (replay / name).read_bytes()
    paths = [Path(name) for name in ("comparacion_analogica.csv", "comparacion_cargas.csv",
                                      "comparacion_transitorio.csv")]
    paths.extend(Path(mode) / item.name for mode in ("pre", "post") for item in sorted((main / mode).glob("*.csv")))
    for path in paths:
        a, b = (read_csv(folder / path) for folder in (main, replay))
        report["tablas"][path.as_posix()] = {"filas": len(a), "exacta": a == b}
    for mode in ("pre", "post"):
        path = f"{mode}/resumen.json"
        report["archivos"][path] = json.loads((main / path).read_text()) == json.loads((replay / path).read_text())
    report["coincide"] = all(report["archivos"].values()) and all(item["exacta"] for item in report["tablas"].values())
    (main.parent / "cotejo_reproduccion.json").write_text(json.dumps(report, indent=2) + "\n")
    if not report["coincide"]:
        raise SystemExit("Las corridas difieren. Revisar cotejo_reproduccion.json")


if __name__ == "__main__":
    if len(sys.argv) == 1:
        compare_table(Path.cwd())
    else:
        compare_replay(*(Path(arg).resolve() for arg in sys.argv[1:]))
