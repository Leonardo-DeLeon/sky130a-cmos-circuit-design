import os
import bisect
import csv
import math
import re
import shlex
import subprocess
from pathlib import Path

NGSPICE = os.environ.get("SKY130_NGSPICE", "ngspice")


def csv_write(path, rows):
    with path.open("w", newline="") as target:
        writer = csv.DictWriter(target, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def read_data(name, columns, points=None):
    rows = []
    with Path(name).open() as handle:
        next(handle)
        for line in handle:
            values = [float(value) for value in line.split()]
            if len(values) != columns or not all(math.isfinite(val) for val in values):
                raise ValueError(f"{name}: fila inválida {line}")
            rows.append(values)
    if not rows or (points is not None and len(rows) != points):
        raise ValueError(f"{name}: {len(rows)} filas, esperado {points}")
    return rows


def interpolate(y, x, target):
    upper = bisect.bisect_left(x, target)
    if upper < len(x) and target == x[upper]:
        return y[upper]
    if upper == 0 or upper == len(x):
        raise ValueError(f"Interpolación fuera del intervalo: {target}")
    k = (target - x[upper - 1]) / (x[upper] - x[upper - 1])
    return y[upper - 1] + k * (y[upper] - y[upper - 1])


def run_spice(name, circuit, commands, saves, commands_log):
    path = Path(name + ".spice")
    path.write_text(circuit + "\n.save " + " ".join(saves) + "\n.control\n"
                    + "\n".join(("set wr_singlescale", "set wr_vecnames", "set numdgt=16",
                                   *commands, "quit", ".endc", ".end")) + "\n")
    command = [NGSPICE, "-n", "-b", path.name]
    with path.with_suffix(".log").open("w") as log:
        status = subprocess.run(command, stdout=log, stderr=subprocess.STDOUT).returncode
    with commands_log.open("a") as history:
        history.write(f"CWD={Path.cwd()} {shlex.join(command)} exit={status}\n")
    logtext = path.with_suffix(".log").read_text(errors="replace")
    if status or re.search(r"(^\s*(?:error|fatal)\b|simulation interrupted|timestep too small)",
                           logtext, re.I | re.M):
        raise RuntimeError(f"Ngspice: {name}, ver {path.with_suffix('.log')}")


