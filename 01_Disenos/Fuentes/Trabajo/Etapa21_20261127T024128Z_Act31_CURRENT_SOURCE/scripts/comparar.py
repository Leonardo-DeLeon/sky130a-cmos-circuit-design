"""Comparación pre/post y reproducción de tablas y geometría."""
import csv
import json
import math
from pathlib import Path
import sys

from medicion import csv_write, interpolate


def load(path):
    return json.loads(path.read_text())


def scalar_metrics(metrics, prefix=""):
    if isinstance(metrics, dict):
        for name, val in metrics.items():
            yield from scalar_metrics(val, prefix + "." + name)
    elif isinstance(metrics, list):
        for i, val in enumerate(metrics):
            yield from scalar_metrics(val, f"{prefix}[{i}]")
    elif isinstance(metrics, (int, float)):
        yield prefix[1:], metrics


def nominal():
    versions = [load(Path(mode)/"medidas.json") for mode in ("pre","post")]
    pairs = [{k:v for k,v in scalar_metrics(version["nominal"])} for version in versions]
    rows = []
    for key,pre in pairs[0].items():
        post = pairs[1][key]
        rows.append(dict(metrica=key, pre=pre, post=post, diferencia=post-pre,
                         delta_pct=100*(post/pre-1) if pre else ""))
    csv_write(Path("comparacion_pre_post.csv"), rows)
    summary = []
    for filename, qtys in (("dc_394mV.csv",("IOUT_A",)), ("dc_444mV.csv",("IOUT_A",)),
                           ("dc_494mV.csv",("IOUT_A",)), ("bias.csv",("IOUT_A",)),
                           ("zout.csv",("Z_desembebida_ohm", "fase_deg"))):
        with (Path("pre")/filename).open() as f, (Path("post")/filename).open() as g:
            a,b = list(csv.DictReader(f)),list(csv.DictReader(g))
        assert len(a)==len(b)
        for key in qtys:
            diffs = [abs(float(x[key])-float(y[key])) for x,y in zip(a,b)]
            k = max(range(len(diffs)), key=diffs.__getitem__)
            summary.append(dict(tabla=filename, metrica=key, max_delta=diffs[k],
                                barrido=float(next(iter(a[k].values()))),
                                pre=a[k][key],post=b[k][key]))
    csv_write(Path("comparacion_curvas.csv"),summary)


def tolerance(field):
    if field == "tiempo_s":
        return 1e-15
    if field in ("t_asent_ns",):
        return 1e-6
    if field.endswith("_A") or field.endswith("_W") or field.endswith("_S"):
        return 1e-12
    if field.endswith("_ohm"):
        return 1e-3
    return 1e-9


def match(a,b,key):
    return math.isclose(a,b,rel_tol=.001,abs_tol=tolerance(key))


def match_table(a,b):
    with a.open() as f, b.open() as g:
        reader = csv.DictReader(f)
        first, second = list(reader), list(csv.DictReader(g))
        fields = reader.fieldnames
    if a.name == "tran.csv" and [r["tiempo_s"] for r in first] != [r["tiempo_s"] for r in second]:
        mesh = [float(r["tiempo_s"]) for r in second]
        wave = {key:[float(r[key]) for r in second] for key in fields if key!="tiempo_s"}
        second = [dict(tiempo_s=r["tiempo_s"], **{key:interpolate(v,mesh,float(r["tiempo_s"]))
                   for key,v in wave.items()}) for r in first]
    assert len(first)==len(second) and first, a
    max_delta = 0.
    checked = 0
    for orig, replica in zip(first,second):
        assert tuple(orig) == tuple(replica)
        for key in fields:
            try:
                x,y = float(orig[key]),float(replica[key])
            except ValueError:
                assert orig[key]==replica[key], (a,key,orig[key],replica[key])
            else:
                assert match(x,y,key), (a,key,x,y)
                max_delta = max(max_delta, abs(x-y))
            checked += 1
    return checked,max_delta


def reproduce(primary, repeated, output):
    out = []
    for mode in ("pre","post"):
        a,b = primary/mode,repeated/mode
        first,second = [dict(scalar_metrics(load(path/"medidas.json"))) for path in (a,b)]
        assert first.keys()==second.keys()
        assert all(match(v,second[k],k.split(".")[-1]) for k,v in first.items())
        for path in sorted(a.glob("*.csv")):
            count, delta = match_table(path,b/path.name)
            out.append(dict(modelo=mode, archivo=path.name, campos=count, max_diferencia_absoluta=delta))
    for path in ("CURRENT_SOURCE.gds", "conectividad_rc.json"):
        assert (primary/"fisico"/path).read_bytes()==(repeated/"fisico"/path).read_bytes(), path
    a,b = [load(folder/"fisico/klayout.json") for folder in (primary,repeated)]
    assert a == b
    for folder in (primary,repeated):
        for path,top in (("magic.log","CURRENT_SOURCE"),("reimportado/magic.log","GDS_CURRENT_SOURCE")):
            assert f"DRC_COUNT {top} 0" in (folder/"fisico"/path).read_text().splitlines()
        for path in ("CURRENT_SOURCE_lvs.out", "reimportado/CURRENT_SOURCE_gds_lvs.out"):
            report = (folder/"fisico"/path).read_text()
            assert "Final result: Circuits match uniquely." in report and "Cell pin lists are equivalent." in report
    csv_write(output, out)
    print(f"Reproducción conforme: {sum(r['campos'] for r in out)} campos, métricas escalares, RC, GDSII bit a bit, DRC, LVS y KLayout.")


if __name__ == "__main__":
    if len(sys.argv) == 1:
        nominal()
    else:
        reproduce(*(Path(x) for x in sys.argv[1:]))
