"""Coteja las corridas completas, incluido el contenido no temporal del GDSII."""
from collections import Counter
from itertools import zip_longest
from pathlib import Path
import hashlib
import json
import re
import struct
import sys

main, repeat = map(Path, sys.argv[1:3])


def equal_file(relative):
    assert (main / relative).read_bytes() == (repeat / relative).read_bytes(), relative
    return relative


def wave_metrics(mode):
    path = Path(mode) / "ondas.tsv"
    maximum_second = 0.0
    count = 0
    peaks = {period: {"max_delta_V": 0.0, "tiempo_ns": None} for period in
             ("arranque_sin_mando", "secuencia_desde_RESET")}
    with (main / path).open() as a, (repeat / path).open() as b:
        assert next(a) == next(b)
        for first, second in zip_longest(a, b):
            assert first is not None and second is not None
            left, right = list(map(float, first.split())), list(map(float, second.split()))
            maximum_second = max(maximum_second, abs(left[0] - right[0]))
            delta = max(abs(l - r) for l, r in zip(left[1:], right[1:]))
            period = "arranque_sin_mando" if left[0] < 10e-9 else "secuencia_desde_RESET"
            if delta > peaks[period]["max_delta_V"]:
                peaks[period] = {"max_delta_V": delta, "tiempo_ns": left[0]*1e9}
            count += 1
    for run in (main, repeat):
        assert json.loads((run / mode / "resultados.json").read_text())["muestras_tran"] == count
    assert maximum_second < 1e-12, (mode, maximum_second)
    assert peaks["secuencia_desde_RESET"]["max_delta_V"] < 1e-5, (mode, peaks)
    return {"muestras": count, "max_delta_t_s": maximum_second, **peaks}


def gds_records(path):
    content = path.read_bytes()
    dates, body = {}, []
    position = 0
    while position < len(content):
        size, kind, data_type = struct.unpack_from(">HBB", content, position)
        assert size >= 4 and size % 2 == 0 and position + size <= len(content), position
        end = position + size
        if kind in (1, 5):  # BGNLIB y BGNSTR
            assert size == 28 and data_type == 2
            dates[str(position)] = list(struct.unpack_from(">12h", content, position + 4))
            body.append(content[position:position+4])
        else:
            body.append(content[position:end])
        position = end
    return dates, b"".join(body)


def gds(run):
    path = run / "fisico/LATCH_SR.gds"
    sha = hashlib.sha256(path.read_bytes()).hexdigest()
    inventory = json.loads((run / "fisico/LATCH_SR_klayout_aprobado.json").read_text())
    assert inventory["sha256"] == sha
    return sha, inventory, *gds_records(path)


sha_a, kl_a, dates_a, body_a = gds(main)
sha_b, kl_b, dates_b, body_b = gds(repeat)
assert body_a == body_b and kl_a["celdas"] == kl_b["celdas"]
relative_rc = "fisico/LATCH_SR_RC.spice"
rc_a, rc_b = [(run / relative_rc).read_text() for run in (main, repeat)]
cap = re.compile(r"(?im)^c\d+ (.*)$")
assert cap.sub("", rc_a) == cap.sub("", rc_b)
# Las C de un mismo par de nodos coinciden aunque Magic cambie numeración y orden.
assert Counter(cap.findall(rc_a)) == Counter(cap.findall(rc_b))
report = {
    "principal": main.name, "reproduccion": repeat.name,
    "identicos": [equal_file(name) for name in (
        "LATCH_SR.spice", "TB_LATCH_SR.spice", "fisico/LATCH_SR.mag",
        "fisico/NOR2_COMPACT.mag", "fisico/LATCH_SR_lvs.spice",
        "pre/ondas.tsv", "pre/dc.tsv", "pre/ventanas.csv")],
    "gds": {"principal": sha_a, "reproduccion": sha_b,
            "contenido_sin_fechas_identico": True,
            "sha256_contenido_sin_fechas": hashlib.sha256(body_a).hexdigest(),
            "fechas_BGNLIB_BGNSTR_principal": dates_a,
            "fechas_BGNLIB_BGNSTR_reproduccion": dates_b},
    "extraccion_RC": {"mismo_multiconjunto_de_capacitores": True,
                      "orden_de_capacitores_identico": rc_a == rc_b},
    "ondas": {mode: wave_metrics(mode) for mode in ("pre", "post")},
}
for mode in ("pre", "post"):
    outputs = [json.loads((run / mode / "resultados.json").read_text()) for run in (main, repeat)]
    assert all(x["ventanas_aprobadas"] == x["ventanas_totales"] == 15 for x in outputs)
    assert outputs[0]["liberacion"]["estado_final"] == outputs[1]["liberacion"]["estado_final"]
    for run in (main, repeat):
        assert "DRC_COUNT LATCH_SR 0" in (run / "fisico/drc.log").read_text()
        assert "Final result: Circuits match uniquely." in (run / "LATCH_SR_lvs.out").read_text()
print(json.dumps(report, indent=2))
