"""Mide ventanas asentadas y cruces de tensión del Latch SR."""
import csv
import json
import math
import sys
from pathlib import Path

LOW, HIGH, HALF = 0.54, 1.26, 0.9
# Intervalos de entrada y salida esperadas, después de un margen de asentamiento.
WINDOWS = [
    ("RESET inicial", 12, 19.9, 0, 1, 0, 1),
    ("HOLD Q=0 largo", 21.1, 1019.9, 0, 0, 0, 1),
    ("SET 1", 1022, 1029.9, 1, 0, 1, 0),
    ("HOLD Q=1 largo", 1031.1, 2029.9, 0, 0, 1, 0),
    ("RESET 2", 2032, 2039.9, 0, 1, 0, 1),
    ("HOLD Q=0 alternado", 2041.1, 2139.9, 0, 0, 0, 1),
    ("SET 2", 2142, 2149.9, 1, 0, 1, 0),
    ("HOLD Q=1 alternado", 2151.1, 2249.9, 0, 0, 1, 0),
    ("RESET 3", 2252, 2259.9, 0, 1, 0, 1),
    ("HOLD Q=0 previo", 2261.1, 2359.9, 0, 0, 0, 1),
    ("PROHIBIDO", 2362, 2369.9, 1, 1, 0, 0),
    ("SET recuperación", 2472, 2479.9, 1, 0, 1, 0),
    ("HOLD Q=1 recuperado", 2481.1, 2499.9, 0, 0, 1, 0),
    ("RESET recuperación", 2502, 2509.9, 0, 1, 0, 1),
    ("HOLD Q=0 recuperado", 2511.1, 2550, 0, 0, 0, 1),
]
TIMINGS = [("SET 1", 1020, 1, True), ("RESET 2", 2030, 2, False),
           ("SET 2", 2140, 1, True), ("RESET 3", 2250, 2, False),
           ("RESET recuperación", 2500, 2, False)]


def state(value):
    return 0 if value <= LOW else 1 if value >= HIGH else None


def window(waves, begin, end):
    samples = [row for row in waves if begin <= row[0] <= end]
    assert samples and samples[0][0] - begin < 0.021 and end - samples[-1][0] < 0.021
    return samples


def limits(rows, col):
    values = [row[col] for row in rows]
    return min(values), max(values)


def cross(rows, col, up):
    for left, right in zip(rows, rows[1:]):
        a, b = left[col], right[col]
        if (a < HALF <= b) if up else (a > HALF >= b):
            fraction = (HALF - a) / (b - a)
            return left[0] + fraction * (right[0] - left[0])
    raise ValueError(f"Sin cruce en columna {col} de {rows[0][0]} a {rows[-1][0]} ns")


def release(waves):
    rows = window(waves, 2370, 2469.9)
    trigger = cross(rows, 1, False)
    assert abs(trigger - cross(rows, 2, False)) < 1e-8
    final = (state(rows[-1][3]), state(rows[-1][4]))
    settling = None
    if final in {(0, 1), (1, 0)}:
        last_invalid = next(
            (index for index in range(len(rows) - 1, -1, -1)
             if tuple(map(state, rows[index][3:])) != final), -1)
        settling = rows[last_invalid + 1][0] - trigger
    close = [row for row in rows if LOW < row[3] < HIGH and LOW < row[4] < HIGH
             and abs(row[3] - row[4]) <= 0.01]
    close_duration = 0.0
    span_start = None
    previous = None
    for row in close:
        if previous is None or row[0] - previous > 0.021:
            span_start = row[0]
        close_duration = max(close_duration, row[0] - span_start)
        previous = row[0]
    return {
        "liberacion_50_pct_ns": trigger,
        "ventana_final_ns": rows[-1][0],
        "q_final_V": rows[-1][3],
        "qbar_final_V": rows[-1][4],
        "estado_final": list(final),
        "asentamiento_muestreado_ns": settling,
        "max_intervalo_muestreado_ambas_intermedias_delta_le_10mV_ns": close_duration,
        "muestras": len(rows),
        "sondeos": [
            {"ns": row[0], "q_V": row[3], "qbar_V": row[4]}
            for offset in (0.1, 0.2, 0.5, 1, 2, 5, 10, 20, 50, 99)
            for row in [min(rows, key=lambda v: abs(v[0] - trigger - offset))]
        ],
    }


def write_csv(path, records):
    with path.open("w", newline="") as target:
        writer = csv.DictWriter(target, fieldnames=list(records[0]))
        writer.writeheader()
        writer.writerows(records)


def run(directory):
    with (directory / "ondas.tsv").open() as source:
        assert next(source).lower().split() == ["time", "v(s)", "v(r)", "v(q)", "v(qbar)"]
        waves = [tuple(map(float, line.split())) for line in source]
    assert all(len(row) == 5 and all(map(math.isfinite, row)) for row in waves)
    waves = [(row[0] * 1e9, *row[1:]) for row in waves]
    assert all(a[0] < b[0] for a, b in zip(waves, waves[1:]))
    records = []
    for name, begin, end, *expected in WINDOWS:
        rows = window(waves, begin, end)
        ok = all(list(map(state, row[1:])) == expected for row in rows)
        record = {"caso": name, "inicio_ns": begin, "fin_ns": end,
                  "duracion_ns": end - begin, "muestras": len(rows),
                  "SR": "".join(map(str, expected[:2])), "QQbar": "".join(map(str, expected[2:])),
                  "cumple": ok}
        for col, node in enumerate(("S", "R", "Q", "Qbar"), 1):
            record[f"{node}_min_V"], record[f"{node}_max_V"] = limits(rows, col)
        records.append(record)
    write_csv(directory / "ventanas.csv", records)
    delays = []
    for name, start, input_col, up in TIMINGS:
        rows = window(waves, start - 0.02, start + 2)
        input_time = cross(rows, input_col, True)
        output_time = cross(rows, 3, up)
        complement_time = cross(rows, 4, not up)
        assert output_time > input_time and complement_time > input_time, (name, input_time, output_time)
        delays.append({"caso": name, "entrada": "S" if input_col == 1 else "R", "entrada_50_ns": input_time,
                       "q_50_ns": output_time, "qbar_50_ns": complement_time,
                       "retardo_Q_ps": (output_time - input_time) * 1000,
                       "retardo_Qbar_ps": (complement_time - input_time) * 1000})
    write_csv(directory / "retardos.csv", delays)
    dc = (directory / "dc.tsv").read_text().splitlines()
    dc_values = dict(zip(dc[0].lower().split()[1:], map(float, dc[1].split()[1:])))
    for case, expected in [("set", (1, 0)), ("reset", (0, 1)), ("forbid", (0, 0))]:
        assert (state(dc_values[f"v(q_{case})"]), state(dc_values[f"v(qb_{case})"])) == expected, dc_values
    data = {"ventanas_aprobadas": sum(row["cumple"] for row in records),
            "ventanas_totales": len(records), "muestras_tran": len(waves), "dc_V": dc_values,
            "arranque_sin_mando": {"q_V": waves[0][3], "qbar_V": waves[0][4]},
            "liberacion": release(waves)}
    (directory / "resultados.json").write_text(json.dumps(data, indent=2) + "\n")
    assert all(row["cumple"] for row in records), records


if __name__ == "__main__":
    run(Path(sys.argv[1]))
