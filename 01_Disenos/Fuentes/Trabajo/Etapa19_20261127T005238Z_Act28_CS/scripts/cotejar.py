"""Coteja dos corridas y registra límites y diferencias de las extracciones RC."""
import hashlib
import json
import math
from pathlib import Path
import struct
import sys

from comparar import TOPS, read_csv

# Límites inferiores a la resolución usada al informar los resultados.
UNITS = {"V": 1e-5, "Vpp": 1e-5, "µA": .01, "µW": .01, "µS": .005,
         "MHz": .05, "kΩ": .01, "mV": 0, "dB": .001, "°": .01, "%": .001, "V/V": .001}


def limit(key, a, b, unit=None):
    if unit is not None:
        return UNITS[unit]
    if key in ("f_Hz", "vin_solicitado_V", "vin_V", "carga_fF", "vload_V") or "amplitud" in key:
        return 0
    if key.endswith("_Hz"):
        return 1e-4 * max(abs(a), abs(b))
    if "_V_V" in key:
        return UNITS["V/V"]
    if key.endswith(("_V", "_pp_V")) or "_pp_V_" in key:
        return UNITS["V"]
    if key.endswith(("_A", "_W")) or (key.startswith(("n_", "p_")) and key.rsplit("_", 1)[-1] in ("gm", "gds", "gmbs", "id")):
        return 1e-8
    if key.endswith(("vgs", "vds", "vbs", "vth", "vdsat")):
        return UNITS["V"]
    if key.endswith("_ohm"):
        return 10
    if "_deg" in key:
        return UNITS["°"]
    return .001


def diff_rows(a, b):
    assert len(a) == len(b)
    maxima = {}
    mismatches = []
    for i, (left, right) in enumerate(zip(a,b)):
        assert list(left) == list(right)
        for key,x in left.items():
            y = right[key]
            if x == y:
                continue
            try:
                p,q = float(x),float(y)
            except (ValueError, TypeError):
                mismatches.append((i,key,x,y))
                continue
            tol = limit(key,p,q,left.get("unidad"))
            change = abs(p-q)
            col = left.get("parametro",key)
            peak = maxima.get(col, {})
            if not peak or change > peak["delta_abs"]:
                maxima[col] = {"delta_abs": change, "limite": tol}
            if not math.isfinite(change) or change > tol:
                mismatches.append((i,key,x,y,tol))
    return {"filas": len(a), "identicas": a == b, "conformes": not mismatches,
            "deltas_maximos": maxima, "divergencias": mismatches[:20]}


def gds_geometry(path):
    """Conserva todos los registros salvo las parejas de fechas de librería y celda."""
    data = path.read_bytes()
    records = []
    offset = 0
    while offset < len(data):
        length, kind, dtype = struct.unpack_from(">HBB", data, offset)
        assert 4 <= length <= len(data)-offset
        payload = data[offset+4:offset+length]
        if kind in (1,5):
            assert length == 28 and dtype == 2
            payload = bytes(24)
        records.append(data[offset:offset+4]+payload)
        offset += length
    return hashlib.sha256(b"".join(records)).hexdigest()


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def load(path):
    return json.loads(path.read_text())


def cotejar(main, replay):
    totals = {}
    for top in TOPS:
        a,b = main/top,replay/top
        paths = sorted(path.relative_to(a) for path in [*a.glob("*.csv"),*a.glob("pre/*.csv"),*a.glob("post/*.csv")])
        tables = {str(path):diff_rows(read_csv(a/path),read_csv(b/path)) for path in paths}
        summaries = {path:diff_rows([load(a/path)],[load(b/path)])
                     for path in ("pre/resumen.json","post/resumen.json","post/repolarizacion.json")}
        for path,data in {**tables,**summaries}.items():
            if path.startswith("pre/"):
                assert data["identicas"], path
        exact = {}
        for path in (f"{top}.spice",f"{top}_TEST.spice",f"fisico/{top}_lvs.spice",
                     f"fisico/reimportado/{top}_gds_lvs.spice"):
            exact[path] = digest(a/path)==digest(b/path)
        paths = [folder/f"fisico/{top}.mag" for folder in (a,b)]
        shapes = [[line for line in f.read_text().splitlines() if not line.startswith("timestamp ")] for f in paths]
        paths = [folder/f"fisico/{top}.gds" for folder in (a,b)]
        gds = [{"sha256_archivo":digest(path),"sha256_sin_fechas":gds_geometry(path)} for path in paths]
        rc = [load(folder/"fisico/conectividad_rc.json") for folder in (a,b)]
        connectivity = all(rc[0][key]==rc[1][key] for key in (
            "top","orden_esquematico","orden_rc","dispositivos_DGSB"))
        physical = {}
        for folder in (a,b):
            physical[folder.parent.name] = (
                f"DRC_COUNT {top} 0" in (folder/"fisico/magic.log").read_text() and
                f"DRC_COUNT GDS_{top} 0" in (folder/"fisico/reimportado/magic.log").read_text() and
                all("Final result: Circuits match uniquely." in file.read_text()
                    and "Property errors were found" not in file.read_text()
                    for file in (folder/f"fisico/{top}_lvs.out",folder/f"fisico/reimportado/{top}_gds_lvs.out"))
            )
        totals[top] = dict(tablas=tables,resumenes=summaries,netlists_identicos=exact,
                           layout_coincide=shapes[0]==shapes[1],gds=gds,rc=rc,
                           conectividad_rc_coincide=connectivity,cierre_fisico=physical)
        totals[top]["conforme"] = (all(exact.values()) and all(physical.values()) and shapes[0]==shapes[1]
                                  and gds[0]["sha256_sin_fechas"]==gds[1]["sha256_sin_fechas"] and connectivity
                                  and all(row["conformes"] for row in [*tables.values(),*summaries.values()]))
    report = {"principal":str(main),"reproduccion":str(replay),"variantes":totals,
              "conforme":all(item["conforme"] for item in totals.values())}
    (main.parent/"cotejo_reproduccion.json").write_text(json.dumps(report,indent=2,ensure_ascii=False)+"\n")
    assert report["conforme"], "Cotejo fuera de tolerancia"


if __name__ == "__main__":
    cotejar(*(Path(arg).resolve() for arg in sys.argv[1:]))
