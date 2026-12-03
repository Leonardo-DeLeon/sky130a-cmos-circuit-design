"""Cotejo pre/post a polarización común. Reporte por métrica, condición y unidad."""
import csv
import json
from pathlib import Path

KEYS = {
    "dc": ("region_util_min_V", "region_util_max_V", "vout_util_min_V", "vout_util_max_V", "excursion_dc_pp_V"),
    "op": ("vin_Q_V", "vbias_Q_V", "vout_Q_V", "idd_A", "potencia_W", "offset_dc_V", "av_dc_V_V",
           "av_bf_V_V", "av_bf_dB", "av_bsim_V_V", "rout_ac_ohm", "rout_bsim_ohm",
           "rin_abs_1MHz_ohm", "cin_1MHz_F", "m1_gm", "m1_gmbs", "m1_gds", "m2_gm", "m2_gmbs", "m2_gds",
           "m1_vgs", "m1_vbs", "m1_vth", "m1_vdsat", "m1_margen_sat_V",
           "m2_vgs", "m2_vbs", "m2_vth", "m2_vdsat", "m2_margen_sat_V", "m1_region", "m2_region"),
    "ac": ("f3dB_Hz", "av_bf_V_V", "av_bf_dB", "fase_ac_ftr_deg"),
    "carga_resistiva": ("vout_Q_V", "idd_A", "av_bf_V_V", "av_bsim_V_V", "f3dB_Hz"),
    "transitorio": ("amplitud_mV", "ganancia_fundamental_V_V", "fase_deg", "thd_2_a_10_pct",
                     "offset_promedio_V", "vout_pp_V", "m1_margen_sat_min_V", "m2_margen_sat_min_V", "cumple"),
    "carga_escalon": ("delta_vout_V", "rout_incremental_ohm"),
}


def json_read(file):
    return json.loads(Path(file).read_text())


def units(key):
    if key.endswith("_V_V"):
        return "V/V"
    for suffix, unit in (("ohm", "Ω"), ("deg", "°"), ("pct", "%")):
        if key.endswith("_"+suffix):
            return unit
    if key.endswith(("_gm", "_gmbs", "_gds")):
        return "S"
    if "_V" in key and key.rsplit("_", 1)[-1] not in ("Hz",):
        return "V"
    return key.rsplit("_", 1)[-1] if "_" in key else ""


def compare(pre, post):
    rows = []
    for section, keys in KEYS.items():
        if section in ("ac", "carga_resistiva", "transitorio"):
            cases = pre[section]
        else:
            cases = {"nominal": pre[section]}
        for case in cases:
            if case == "primer_fallo_nominal":
                continue
            reference, physical = (pre[section], post[section]) if case == "nominal" else (
                pre[section][case], post[section][case])
            for key in keys:
                a, b = reference[key], physical[key]
                numeric = type(a) in (int, float)
                delta = b-a if numeric else ""
                rows.append(dict(seccion=section, caso=case, metrica=key, unidad=units(key),
                                 pre=a, post=b, delta=delta,
                                 cambio_pct=(100*delta/a if numeric and a else "")))
    return rows


if __name__ == "__main__":
    pre, post = (json_read(f"{mode}/resumen.json") for mode in ("pre", "post"))
    rows = compare(pre, post)
    with Path("comparacion_pre_post.csv").open("w", newline="") as f:
        out = csv.DictWriter(f, fieldnames=rows[0])
        out.writeheader()
        out.writerows(rows)
    assert post["op"]["m1_region"] == post["op"]["m2_region"] == "saturación"
    assert post["transitorio"]["mayor_ensayo_util"]["cumple"]
    print(f"{len(rows)} comparaciones con condiciones equivalentes.")
