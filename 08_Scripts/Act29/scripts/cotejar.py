"""Coteja dos corridas independientes con las tolerancias de CRITERIOS.md."""
import csv
import json
import math
from pathlib import Path
import sys

from comparar import KEYS, json_read

EXACT = ("amplitud_mV", "m1_muestras_triodo", "m2_muestras_triodo", "caso", "carga_ohm",
         "vin_centro_V", "puntos_utiles", "entrada_en_region_DC", "lineal", "cumple")
ABSOLUTE = {"vin_Q_V": .0005, "vbias_Q_V": .0005, "vout_Q_V": .0005,
            "offset_dc_V": .0005, "offset_promedio_V": .002, "av_bf_dB": .05,
            "error_fase_deg": .05, "fase_ac_ftr_deg": .05, "fase_deg": .05,
            "thd_2_a_10_pct": .02, "error_ganancia_pct": .05}
NUMBER_KEYS = set(key for fields in KEYS.values() for key in fields)
NUMBER_KEYS |= set(EXACT) | set(ABSOLUTE)


def check(value, other, key):
    if type(value) not in (int, float) or key in EXACT:
        return value == other, "exacta"
    if key in ABSOLUTE:
        tolerance = ABSOLUTE[key]
        return abs(other-value) <= tolerance, f"{tolerance:g} absoluta"
    if key.endswith("_V") and not key.endswith("_V_V"):
        return abs(other-value) <= .002, "0.002 V absoluta"
    tolerance = .02 if key in ("f3dB_Hz", "rin_abs_1MHz_ohm", "cin_1MHz_F") else .005
    return math.isclose(value, other, rel_tol=tolerance, abs_tol=0), f"{100*tolerance:g} % relativa"


def add(rows, key, a, b, context):
    passed, tolerance = check(a, b, key)
    rows.append(dict(contexto=context, clave=key, principal=a, reproduccion=b,
                     tolerancia=tolerance, coincide=passed))


def summary_checks(a, b, rows, path):
    for key, value in a.items():
        other = b[key]
        full = path + "." + key
        if isinstance(value, dict):
            summary_checks(value, other, rows, full)
        elif key in NUMBER_KEYS or type(value) in (str, bool) or value is None:
            add(rows, key, value, other, full)


def records(path):
    with path.open(newline="") as f:
        for row in csv.DictReader(f):
            yield {k: (float(v) if v not in ("", "True", "False") and k != "caso" else v)
                   for k, v in row.items()}


def verify_physical(run):
    folder = run/"fisico"
    for physical in folder, folder/"reimportado":
        suffix = "_lvs.out" if physical == folder else "_gds_lvs.out"
        lvs = (physical/("SOURCE_FOLLOWER" + suffix)).read_text()
        assert lvs.count("Final result: Circuits match uniquely.") == 1
        assert "Cell pin lists are equivalent." in lvs and "Property errors" not in lvs
        magic = (physical/"magic.log").read_text()
        expected = "DRC_COUNT SOURCE_FOLLOWER 0" if physical == folder else "DRC_COUNT GDS_SOURCE_FOLLOWER 0"
        assert expected in magic.splitlines()
    return json_read(folder/"klayout.json"), json_read(folder/"conectividad_rc.json")


def main(primary, independent):
    rows = []
    for mode in ("pre", "post"):
        summary_checks(json_read(primary/mode/"resumen.json"), json_read(independent/mode/"resumen.json"), rows, mode)
        for name in ("barrido_vbias", "transitorio_medidas"):
            reference, repeat = (list(records(run/mode/(name + ".csv"))) for run in (primary, independent))
            assert len(reference) == len(repeat)
            for index, (a, b) in enumerate(zip(reference, repeat)):
                for key in a.keys() & NUMBER_KEYS:
                    add(rows, key, a[key], b[key], f"{mode}.{name}[{index}]")
    a, rc_a = verify_physical(primary)
    b, rc_b = verify_physical(independent)
    k_gds = ("top", "celdas", "capas", "canales_W_L_um", "taps", "puertos", "sha256_geometria")
    k_rc = ("top", "orden_esquematico", "orden_rc", "dispositivos_DGSB", "permutaciones_rc_por_puerta")
    physical = {k: a[k] == b[k] for k in k_gds}
    physical.update({k: rc_a[k] == rc_b[k] for k in k_rc})
    report = {"principal": primary.name, "reproduccion": independent.name,
              "cotejos_electricos": len(rows), "cotejos_fisicos": physical,
              "gds_identico_binario": a["sha256_gds"] == b["sha256_gds"],
              "rc_identico_binario": rc_a["rc_sha256"] == rc_b["rc_sha256"],
              "gds_sha256": [item["sha256_gds"] for item in (a, b)],
              "rc_sha256": [item["rc_sha256"] for item in (rc_a, rc_b)],
              "resistores": [item["resistores"] for item in (rc_a, rc_b)],
              "capacitores": [item["capacitores"] for item in (rc_a, rc_b)],
              "cumple": all(row["coincide"] for row in rows) and all(physical.values())}
    Path("cotejo_reproduccion.json").write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n")
    with Path("cotejo_reproduccion.csv").open("w", newline="") as f:
        output = csv.DictWriter(f, fieldnames=rows[0])
        output.writeheader()
        output.writerows(rows)
    print(json.dumps(report, indent=2, ensure_ascii=False))
    assert report["cumple"]


if __name__ == "__main__":
    main(*map(Path, sys.argv[1:]))
