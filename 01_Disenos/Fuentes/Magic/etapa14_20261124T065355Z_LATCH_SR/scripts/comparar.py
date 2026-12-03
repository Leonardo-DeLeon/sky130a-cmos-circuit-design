"""Compara simulaciones, ventanas y retardos del mismo banco PWL."""
import csv
import json
import sys
from pathlib import Path

run = Path(sys.argv[1])


def read(mode, name):
    with (run / mode / name).open() as source:
        return list(csv.DictReader(source))


records = []
for before, after in zip(read("pre", "retardos.csv"), read("post", "retardos.csv")):
    assert before["caso"] == after["caso"]
    for output in ("Q", "Qbar"):
        key = f"retardo_{output}_ps"
        pre, post = float(before[key]), float(after[key])
        records.append({"caso": before["caso"], "entrada": before["entrada"],
                        "salida": output, "pre_ps": pre, "post_rc_ps": post,
                        "diferencia_ps": post-pre, "diferencia_pct": (post/pre-1)*100})
with (run / "comparacion_retardos.csv").open("w", newline="") as target:
    writer = csv.DictWriter(target, fieldnames=list(records[0]))
    writer.writeheader()
    writer.writerows(records)

results = {model: json.loads((run / model / "resultados.json").read_text())
           for model in ("pre", "post")}
windows = {model: read(model, "ventanas.csv") for model in results}
assert [row["caso"] for row in windows["pre"]] == [row["caso"] for row in windows["post"]]
for model, data in results.items():
    data["HOLDS"] = [row for row in windows[model] if row["caso"].startswith("HOLD")]
    data["PROHIBIDO"] = next(row for row in windows[model] if row["caso"] == "PROHIBIDO")
(run / "comparacion_funcional.json").write_text(json.dumps(results, indent=2) + "\n")
