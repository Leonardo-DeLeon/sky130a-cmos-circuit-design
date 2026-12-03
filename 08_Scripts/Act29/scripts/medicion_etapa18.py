"""Genera y ejecuta los análisis a partir del netlist del banco Xschem."""
import bisect
import csv
import hashlib
import json
import math
import os
import re
import shlex
import subprocess
import sys
from pathlib import Path

NGSPICE = os.environ.get("SKY130_NGSPICE", "ngspice")
TRANS_HZ = 1e6
LOADS = (10, 50, 100)
AMPLITUDES_MV = (0.25, 0.5, 1, 2, 3, 4, 5, 6, 7.5, 10, 12.5, 15, 20, 21, 22, 24, 25, 30, 40, 50)
DEVICE_FIELDS = ("gm", "gds", "vds", "vdsat", "vgs", "vth", "id")
VDD = 1.8
INJECT_A = 1e-6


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


def configure(bank, post):
    bank = re.sub(r"^\.(op|dc|ac|tran|end)\b.*\n", "", bank, flags=re.I | re.M)
    assert len(re.findall(r"^xdut vin vdd 0 vout inver$", bank, re.M | re.I)) == 1
    assert ".param VB=" in bank and bank.count(".lib ") == 1
    if post:
        rc = Path("../fisico/INV_RC.spice").resolve()
        text = rc.read_text()
        assert re.search(r"^\.subckt INV input out VDD GND$", text, re.M)
        bank = re.sub(r"\.subckt inver input VDD GND out\n.*?\n\.ends\n", "", bank, flags=re.S)
        bank = re.sub(r"^\.GLOBAL VDD\n", "", bank, flags=re.M)
        bank = re.sub(r"^xdut vin vdd 0 vout inver$", "xDUT VIN VOUT VDD 0 INV", bank, flags=re.I | re.M)
        bank += f'\n.include "{rc}"\n'
    return bank + f"\n.param IAC=0\nIINJECT 0 VOUT DC 0 AC 'IAC'\n"


def device_params(post):
    mapping = {"n": "x1" if post else "xm1", "p": "x0" if post else "xm2"}
    vectors = {}
    for kind, instance in mapping.items():
        element = f"m.xdut.{instance}.msky130_fd_pr__{kind}fet_01v8"
        for attr in DEVICE_FIELDS:
            vectors[f"{kind}_{attr}"] = f"@{element}[{attr}]"
    return vectors


def device_values(values):
    params = dict(zip((f"{c}_{p}" for c in "np" for p in DEVICE_FIELDS), values))
    for kind in "np":
        params[f"{kind}_margen_sat_V"] = abs(params[f"{kind}_vds"]) - abs(params[f"{kind}_vdsat"])
        params[f"{kind}_sobreumbral_V"] = abs(params[f"{kind}_vgs"]) - abs(params[f"{kind}_vth"])
    return params


def saturated(params, kind):
    return params[f"{kind}_margen_sat_V"] > 0 and params[f"{kind}_sobreumbral_V"] > 0


def zero_crossing(x1, x2, y1, y2):
    return x1 - y1 * (x2 - x1) / (y2 - y1)


def dc_sweep(circuit, saves, params, history):
    commands = ["dc VIN 0 1.8 0.0001",
                "wrdata dc_original.tsv v(vin) v(vout) i(vvdd) " + " ".join(params.values()),
                "write dc.raw v(vin) v(vout) i(vvdd)", "destroy all"]
    run_spice("dc", circuit, commands, saves, history)
    data = read_data("dc_original.tsv", 4 + len(params), 18001)
    x = [row[1] for row in data]
    y = [row[2] for row in data]
    slope = [(y[1] - y[0]) / (x[1] - x[0])]
    slope.extend((y[i + 1] - y[i - 1]) / (x[i + 1] - x[i - 1]) for i in range(1, len(x) - 1))
    slope.append((y[-1] - y[-2]) / (x[-1] - x[-2]))
    rows = [
        {"vin_V": vin, "vout_V": vout, "idd_A": -ivdd, "av_diferencial_V_V": gain,
         **device_values(devices)}
        for (_, vin, vout, ivdd, *devices), gain in zip(data, slope)
    ]
    csv_write(Path("dc.csv"), rows)
    peak = min(range(len(slope)), key=slope.__getitem__)
    assert all(saturated(rows[peak], c) for c in "np")
    crossings = [zero_crossing(x[i - 1], x[i], y[i - 1] - x[i - 1], y[i] - x[i])
                 for i in range(1, len(x)) if y[i - 1] >= x[i - 1] and y[i] < x[i]]
    assert len(crossings) == 1
    useful = [s <= 0.90 * slope[peak] and all(saturated(row, c) for c in "np")
              for row, s in zip(rows, slope)]
    left = next(i + 1 for i in range(peak, -1, -1) if not useful[i])
    right = next(i - 1 for i in range(peak, len(useful)) if not useful[i])
    summary = {
        "vin_max_ganancia_V": round(x[peak], 4), "vout_max_ganancia_V": y[peak],
        "ganancia_max_V_V": slope[peak], "vin_igual_vout_V": crossings[0],
        "ganancia_cruce_V_V": interpolate(slope, x, crossings[0]),
        "region_util_min_V": x[left], "region_util_max_V": x[right],
    }
    return summary, x, slope


def read_ac(tag):
    data = read_data(tag + ".tsv", 3, 801)
    return [(frequency, complex(re_h, im_h)) for frequency, re_h, im_h in data]


def ac_metrics(tag):
    data = read_ac(tag)
    db0 = 20 * math.log10(abs(data[0][1]))
    rows = []
    for frequency, h in data:
        db = 20 * math.log10(abs(h))
        phase = math.degrees(math.atan2(h.imag, h.real))
        if rows:
            phase -= 360 * round((phase - rows[-1]["fase_deg"]) / 360)
        rows.append({"f_Hz": frequency, "real_V_V": h.real, "imag_V_V": h.imag,
                     "magnitud_V_V": abs(h), "magnitud_dB": db, "fase_deg": phase})
    csv_write(Path(tag + ".csv"), rows)
    for p, q in zip(rows, rows[1:]):
        a, b = p["magnitud_dB"] - db0 + 3, q["magnitud_dB"] - db0 + 3
        if a >= 0 > b:
            f3 = 10 ** zero_crossing(math.log10(p["f_Hz"]), math.log10(q["f_Hz"]), a, b)
            break
    else:
        raise ValueError(f"{tag}: falta cruce de −3 dB")
    phase1 = math.degrees(math.atan2(data[0][1].imag, data[0][1].real))
    h1m = min(data, key=lambda item: abs(item[0] - TRANS_HZ))[1]
    return {"av_bf_V_V": data[0][1].real, "magnitud_bf_V_V": abs(data[0][1]), "av_bf_dB": db0,
            "fase_bf_deg": phase1, "f3dB_Hz": f3, "ancho_banda_Hz": f3,
            "magnitud_ac_ftr_V_V": abs(h1m),
            "fase_ac_ftr_deg": math.degrees(math.atan2(h1m.imag, h1m.real))}


def harmonic(signal, times, order):
    return 2 / len(times) * sum(v * complex(math.cos(arg), -math.sin(arg))
                                 for v, arg in zip(signal, (2 * math.pi * TRANS_HZ * order * t for t in times)))


def transient_metrics(tag, amplitude, ac_1m, useful):
    rows = read_data(tag + ".tsv", 3)
    # Salida uniforme de Ngspice con el primer y el último ciclo fuera de la medida.
    samples = [(t, vin, vout) for t, vin, vout in rows if 2.9999e-6 <= t < 6.9999e-6]
    assert len(samples) == 4000
    t, vin, vout = zip(*samples)
    fundamentals = [harmonic(u, t, 1) for u in (vin, vout)]
    harmonics = [abs(harmonic(vout, t, k)) for k in range(2, 11)]
    h = fundamentals[1] / fundamentals[0]
    thd = math.sqrt(sum(value ** 2 for value in harmonics)) / abs(fundamentals[1])
    phase = math.degrees(math.atan2(h.imag, h.real))
    gain_error = 100 * (abs(h) / ac_1m["magnitud_ac_ftr_V_V"] - 1)
    phase_error = (phase - ac_1m["fase_ac_ftr_deg"] + 180) % 360 - 180
    rail_margin = min(min(vout), VDD - max(vout))
    in_region = min(vin) >= useful[0] and max(vin) <= useful[1]
    return {"amplitud_mV": amplitude, "ganancia_fundamental_V_V": abs(h), "fase_deg": phase,
            "error_ganancia_pct": gain_error, "error_fase_deg": phase_error, "thd_2_a_10_pct": 100 * thd,
            "h2_pct": 100 * harmonics[0] / abs(fundamentals[1]),
            "h3_pct": 100 * harmonics[1] / abs(fundamentals[1]),
            "vout_pp_V": max(vout) - min(vout), "vout_min_V": min(vout), "vout_max_V": max(vout),
            "margen_riel_V": rail_margin, "entrada_en_region_DC": in_region,
            "lineal": 100 * thd <= 1 and abs(gain_error) <= 2 and abs(phase_error) <= 1 and rail_margin >= .010}


def main(mode):
    bank = Path("TB_INV_AMP.spice").resolve()
    history = Path("comandos.log").resolve()
    folder = Path(mode)
    folder.mkdir()
    post = mode == "post"
    os.chdir(folder)
    dev_params = device_params(post)
    saves = ["v(vin)", "v(vout)", "i(vvdd)", *dev_params.values()]
    circuit = configure(bank.read_text(), post)
    summary, x, slope = dc_sweep(circuit, saves, dev_params, history)
    vb = (json.loads(Path("../pre/resumen.json").read_text())["vin_Q_V"] if post
          else summary["vin_max_ganancia_V"])
    commands = [f"alterparam VB={vb:.4f}", "reset", "op", "setscale v(vin)",
                "wrdata op.tsv v(vout) i(vvdd) " + " ".join(dev_params.values()),
                "write op.raw v(vin) v(vout) i(vvdd) " + " ".join(dev_params.values()), "destroy all"]
    for load in LOADS:
        tag = f"ac_{load}f"
        commands.extend([f"alterparam CL={load}f", "reset", "ac dec 100 1k 100G",
                         "let h = v(vout)/v(vin)", f"wrdata {tag}.tsv h",
                         f"write {tag}.raw v(vin) v(vout) h", "destroy all"])
    commands.extend(["alterparam CL=10f", "alterparam VAC=0", f"alterparam IAC={INJECT_A}", "reset",
                     "ac dec 100 1k 100G", f"let z = v(vout)/{INJECT_A}", "wrdata rout.tsv z",
                     "write rout.raw v(vout) z", "destroy all", "alterparam VAC=1", "alterparam IAC=0"])
    for amplitude in AMPLITUDES_MV:
        tag = f"tran_{amplitude:g}mV"
        commands.extend([f"alterparam VA={amplitude / 1000}", "reset", "tran 1n 8u 0 1n",
                         f"write {tag}.raw v(vin) v(vout) i(vvdd)", "linearize v(vin) v(vout)",
                         f"wrdata {tag}.tsv v(vin) v(vout)", "destroy all"])
    run_spice("respuesta", circuit, commands, saves, history)
    (vin, vout, ivdd, *params), = read_data("op.tsv", 3 + len(dev_params), 1)
    assert abs(vin - vb) < 1e-8
    values = device_values(params)
    assert all(saturated(values, c) for c in "np")
    gds = values["n_gds"] + values["p_gds"]
    gm = values["n_gm"] + values["p_gm"]
    dc_gain = interpolate(slope, x, vb)
    ac = {load: ac_metrics(f"ac_{load}f") for load in LOADS}
    low_frequency_z = read_ac("rout")[0][1]
    useful = summary["region_util_min_V"], summary["region_util_max_V"]
    tran = [transient_metrics(f"tran_{amp:g}mV", amp, ac[10], useful) for amp in AMPLITUDES_MV]
    csv_write(Path("transitorio_medidas.csv"), tran)
    csv_write(Path("ac_medidas.csv"), [{"carga_fF": load, **item} for load, item in ac.items()])
    first_fail = next(i for i, row in enumerate(tran) if not row["lineal"])
    assert first_fail > 0 and not any(row["lineal"] for row in tran[first_fail:])
    assert abs(dc_gain / ac[10]["av_bf_V_V"] - 1) <= 0.005
    assert abs((-gm / gds) / dc_gain - 1) <= 0.20
    assert all(row["lineal"] for row in tran if row["amplitud_mV"] <= 1)
    assert tran[-1]["thd_2_a_10_pct"] > tran[first_fail - 1]["thd_2_a_10_pct"]
    assert TRANS_HZ < ac[10]["f3dB_Hz"] / 20
    assert ac[10]["f3dB_Hz"] > ac[50]["f3dB_Hz"] > ac[100]["f3dB_Hz"]
    summary.update(**values, vin_Q_V=vin, vout_Q_V=vout, idd_A=-ivdd, potencia_W=-VDD * ivdd,
                   av_dc_V_V=dc_gain, av_gm_gds_V_V=-gm / gds,
                   av_gm_gds_vs_dc_pct=100 * ((-gm / gds) / dc_gain - 1),
                   rout_gds_ohm=1 / gds, rout_ac_ohm=low_frequency_z.real, **ac[10],
                   max_amplitud_lineal_mV=tran[first_fail - 1]["amplitud_mV"],
                   primera_amplitud_fuera_criterio_mV=tran[first_fail]["amplitud_mV"],
                   thd_1mV_pct=next(row["thd_2_a_10_pct"] for row in tran if row["amplitud_mV"] == 1),
                   thd_50mV_pct=tran[-1]["thd_2_a_10_pct"],
                   extraccion_sha256=(hashlib.sha256(Path("../fisico/INV_RC.spice").read_bytes()).hexdigest()
                                      if post else None))
    Path("resumen.json").write_text(json.dumps(summary, indent=2) + "\n")


if __name__ == "__main__":
    assert sys.argv[1] in ("pre", "post")
    main(sys.argv[1])
