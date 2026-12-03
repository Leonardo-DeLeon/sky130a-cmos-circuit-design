"""Caracterización de fuente común, reutilizando las medidas numéricas de la Etapa 18."""
import json
import os
from pathlib import Path
import re
import sys

from medicion_etapa18 import (ac_metrics, csv_write, interpolate, read_ac, read_data,
                             run_spice, transient_metrics, TRANS_HZ, INJECT_A)

FIELDS = ("gm", "gds", "gmbs", "vds", "vdsat", "vgs", "vth", "vbs", "id")
LOADS = (10, 50, 100)
AMPS = (0.1, 0.25, 0.5, 1, 2, 3, 4, 5, 6, 7.5, 8, 9, 10, 11, 12, 15, 20, 30, 50)
SWEEP_VP = (0, 0.15, 0.30, 0.45, 0.60)
VDD = 1.8
VDS_MARGIN = 0.03
OVERDRIVE_MARGIN = 0.02
RAIL_MARGIN = 0.10
PORTS = {"vin": "VIN", "vout": "VOUT", "vdd": "VDD", "gnd": "0", "vload": "VLOAD"}
MODELS = {"sky130_fd_pr__nfet_01v8": "n", "sky130_fd_pr__pfet_01v8": "p"}


def local_devices(netlist):
    return {MODELS[token.lower()]: parts[0].lower()
            for line in netlist.splitlines() if line.lower().startswith("x")
            for parts in [line.split()] for token in parts if token.lower() in MODELS}


def prepare(bank, top, post):
    # Valida el DUT y sus fuentes. La sustitución RC mapea por nombre de puerto.
    bank = re.sub(r"^\.(op|dc|ac|tran|end)\b.*\n", "", bank, flags=re.I | re.M)
    assert not re.search(r"^\s*\.(include|control|shell)\b", bank, re.I | re.M)
    assert ".param VB=" in bank and bank.count(".lib ") == 1
    original = re.search(r"^\.subckt " + top + r" (.*?)\n(.*?)^\.ends\b.*\n", bank, re.S | re.M | re.I)
    assert original
    original_pins = [p.lower() for p in original[1].split()]
    match = re.search(r"^xdut (.*?) " + top + r"$", bank, re.I | re.M)
    assert match and [n.lower() for n in match[1].split()] == [PORTS[p].lower() for p in original_pins]
    if post:
        rc = Path(f"../fisico/{top}_RC.spice").resolve()
        text = rc.read_text()
        pins = re.search(r"^\.subckt " + top + r" (.*)$", text, re.I | re.M)[1].lower().split()
        assert len(pins) == len(original_pins) and set(pins) == set(original_pins)
        bank = bank.replace(original[0], "").replace(match[0], "xDUT " + " ".join(PORTS[p] for p in pins) + " " + top)
        bank += f'\n.include "{rc}"\n'
    else:
        text = original[2]
    assert bool(re.search(r"^RD VDD VOUT 20k\b", bank, re.M | re.I)) == (top == "CS_AMP")
    assert bool(re.search(r"^VBIAS VLOAD 0 ", bank, re.M | re.I)) == (top == "CS_TRIODE_LOAD")
    return bank + "\n.param IAC=0\nIINJECT 0 VOUT DC 0 AC 'IAC'\n", local_devices(text)


def save_device(devices):
    return [f"@m.xdut.{instance}.msky130_fd_pr__{kind}fet_01v8[{attr}]"
            for kind, instance in devices.items() for attr in FIELDS]


def device_row(values, devices):
    params = dict(zip((f"{kind}_{name}" for kind in devices for name in FIELDS), values))
    for kind in devices:
        overdrive = abs(params[f"{kind}_vgs"]) - abs(params[f"{kind}_vth"])
        margin = abs(params[f"{kind}_vds"]) - abs(params[f"{kind}_vdsat"])
        params[f"{kind}_sobreumbral_V"] = overdrive
        params[f"{kind}_margen_sat_V"] = margin
        params[f"{kind}_region"] = "bajo umbral" if overdrive <= 0 else ("saturación" if margin >= 0 else "triodo")
    return params


def dc_rows(path, vectors, devices, vp, points):
    data = read_data(path, 4 + len(vectors), points)
    step = VDD / (points - 1)
    for i, (swept, actual, *_) in enumerate(data):
        expected = i * step
        if abs(swept - expected) > 1e-8 or abs(actual - expected) > 1e-8:
            raise ValueError(f"{path}: muestra {i}, solicitado {expected} V, barrido {swept} V, Vin {actual} V")
    x = [row[1] for row in data]
    y = [row[2] for row in data]
    assert abs(x[0]) < 1e-10 and abs(x[-1] - VDD) < 1e-8
    rows = []
    for i, (swept, vin, vout, ivdd, *devs) in enumerate(data):
        first, last = max(i - 1, 0), min(i + 1, len(x) - 1)
        slope = (y[last] - y[first]) / (x[last] - x[first])
        params = device_row(devs, devices)
        eligible = (slope < -1 and RAIL_MARGIN <= vout <= VDD - RAIL_MARGIN
                    and params["n_sobreumbral_V"] >= OVERDRIVE_MARGIN
                    and params["n_margen_sat_V"] >= VDS_MARGIN)
        if "p" in devices:
            eligible = (eligible and params["p_sobreumbral_V"] >= OVERDRIVE_MARGIN
                        and params["p_margen_sat_V"] <= -VDS_MARGIN)
        rows.append({"vin_V": vin, "vout_V": vout, "idd_A": -ivdd, "av_diferencial_V_V": slope,
                     "vin_solicitado_V": swept, "vload_V": vp, **params, "util": eligible})
    return rows


def useful_summary(rows, devices):
    inds = [i for i, row in enumerate(rows) if row["util"]]
    if not inds:
        return {}
    assert inds[-1] - inds[0] + 1 == len(inds), "Intervalo útil discontinuo"
    segment = [rows[i] for i in inds]
    first, last = segment[0], segment[-1]
    target = (first["vout_V"] + last["vout_V"]) / 2
    center = min(segment, key=lambda row: abs(row["vout_V"] - target))
    strongest = min(rows, key=lambda row: row["av_diferencial_V_V"])
    useful_peak = min(segment, key=lambda row: row["av_diferencial_V_V"])
    summary = {
        "region_util_min_V": first["vin_V"],
        "region_util_max_V": last["vin_V"],
        "vout_util_min_V": last["vout_V"],
        "vout_util_max_V": first["vout_V"],
        "excursion_dc_pp_V": first["vout_V"] - last["vout_V"],
        "vin_centro_V": round(center["vin_V"], 4),
        "vout_centro_V": center["vout_V"],
        "vin_max_ganancia_V": strongest["vin_V"],
        "ganancia_max_V_V": strongest["av_diferencial_V_V"],
        "vin_max_ganancia_util_V": useful_peak["vin_V"],
        "ganancia_max_util_V_V": useful_peak["av_diferencial_V_V"],
        "n_margen_sat_min_V": min(row["n_margen_sat_V"] for row in segment),
        "n_sobreumbral_min_V": min(row["n_sobreumbral_V"] for row in segment),
    }
    if "p" in devices:
        summary["p_margen_triodo_min_V"] = min(-row["p_margen_sat_V"] for row in segment)
        summary["p_sobreumbral_min_V"] = min(row["p_sobreumbral_V"] for row in segment)
    return summary


def scan_dc(circuit, saves, vectors, devices, history, post):
    controls = []
    explore = not post and "p" in devices
    for vp in SWEEP_VP[1:] if explore else ():
        tag = f"vp_{vp:.2f}"
        controls += [f"alterparam VP={vp}", "reset", "dc VIN 0 1.8 0.002",
                     f"wrdata {tag}.tsv v(vin) v(vout) i(vvdd) " + " ".join(vectors), "destroy all"]
    controls += ["alterparam VP=0", "reset", "dc VIN 0 1.8 0.0002",
                 "wrdata dc.tsv v(vin) v(vout) i(vvdd) " + " ".join(vectors),
                 "write dc.raw v(vin) v(vout) i(vvdd)", "destroy all"]
    run_spice("dc", circuit, controls, saves, history)
    fine = dc_rows("dc.tsv", vectors, devices, 0, 9001)
    csv_write(Path("dc.csv"), fine)
    summary = useful_summary(fine, devices)
    if explore:
        all_biases = [dict(vload_V=0, **summary)]
        for vp in SWEEP_VP[1:]:
            tag = f"vp_{vp:.2f}"
            rows = dc_rows(tag + ".tsv", vectors, devices, vp, 901)
            csv_write(Path(tag + ".csv"), rows)
            result = useful_summary(rows, devices)
            all_biases.append(dict(vload_V=vp, **result))
        csv_write(Path("barrido_vload.csv"), all_biases)
        assert max(all_biases, key=lambda item: item.get("excursion_dc_pp_V", 0))["vload_V"] == 0
    return fine, summary


def run_response(circuit, saves, vectors, vb, repol, history):
    commands = [f"alterparam VB={vb:.4f}", "reset", "op", "show", "setscale v(vin)",
                "wrdata op.tsv v(vout) i(vvdd) " + " ".join(vectors),
                "write op.raw v(vin) v(vout) i(vvdd) " + " ".join(vectors), "destroy all"]
    for load in LOADS:
        tag = f"ac_{load}f"
        commands += [f"alterparam CL={load}f", "reset", "ac dec 100 1k 100G",
                     "let h = v(vout)/v(vin)", f"wrdata {tag}.tsv h",
                     f"write {tag}.raw v(vin) v(vout) h", "destroy all"]
    commands += ["alterparam CL=10f", "alterparam VAC=0", f"alterparam IAC={INJECT_A}", "reset",
                 "ac dec 100 1k 100G", f"let z = v(vout)/{INJECT_A}", "wrdata rout.tsv z",
                 "write rout.raw v(vout) z", "destroy all", "alterparam VAC=1", "alterparam IAC=0"]
    for amplitude in AMPS:
        tag = f"tran_{amplitude:g}mV"
        commands += [f"alterparam VA={amplitude / 1000}", "reset", "tran 1n 8u 0 1n",
                     f"write {tag}.raw v(vin) v(vout) i(vvdd)", "linearize v(vin) v(vout)",
                     f"wrdata {tag}.tsv v(vin) v(vout)", "destroy all"]
    if repol is not None:
        commands += [f"alterparam VB={repol:.4f}", "reset", "op", "show", "setscale v(vin)",
                     "wrdata repol_op.tsv v(vout) i(vvdd) " + " ".join(vectors), "destroy all",
                     "ac dec 100 1k 100G", "let h = v(vout)/v(vin)", "wrdata repol_ac.tsv h", "destroy all"]
    run_spice("respuesta", circuit, commands, saves, history)


def op_metrics(tag, count, devices):
    (vin, vout, ivdd, *values), = read_data(tag + ".tsv", 3 + count, 1)
    params = device_row(values, devices)
    gds = params["n_gds"] + (params["p_gds"] if "p" in devices else 1 / 20000)
    assert params["n_region"] == "saturación"
    if "p" in devices:
        assert params["p_region"] == "triodo"
    return dict(vin_Q_V=vin, vout_Q_V=vout, idd_A=-ivdd, potencia_W=-VDD * ivdd,
                rout_gds_ohm=1 / gds, av_gm_gds_V_V=-params["n_gm"] / gds, **params)


def main(top, mode):
    post = mode == "post"
    bank = Path(f"{top}_TEST.spice").resolve()
    history = Path("comandos.log").resolve()
    Path(mode).mkdir()
    os.chdir(mode)
    circuit, devices = prepare(bank.read_text(), top, post)
    assert set(devices) == ({"n", "p"} if top == "CS_TRIODE_LOAD" else {"n"})
    vectors = save_device(devices)
    saves = ["v(vin)", "v(vout)", "i(vvdd)", *vectors]
    dc, summary = scan_dc(circuit, saves, vectors, devices, history, post)
    pre_summary = json.loads(Path("../pre/resumen.json").read_text()) if post else None
    vb = pre_summary["vin_Q_V"] if post else summary["vin_centro_V"]
    run_response(circuit, saves, vectors, vb, summary["vin_centro_V"] if post else None, history)
    if post:
        alternate = op_metrics("repol_op", len(vectors), devices)
        alternate.update(ac_metrics("repol_ac"))
        Path("repolarizacion.json").write_text(json.dumps(alternate, indent=2, ensure_ascii=False) + "\n")
    op = op_metrics("op", len(vectors), devices)
    assert abs(vb - op["vin_Q_V"]) < 1e-9
    assert summary["region_util_min_V"] <= vb <= summary["region_util_max_V"]
    ac = {load: ac_metrics(f"ac_{load}f") for load in LOADS}
    csv_write(Path("ac_medidas.csv"), [{"carga_fF": load, **result} for load, result in ac.items()])
    z = read_ac("rout")[0][1]
    dc_gain = interpolate([row["av_diferencial_V_V"] for row in dc], [row["vin_V"] for row in dc], vb)
    assert abs(dc_gain / ac[10]["av_bf_V_V"] - 1) <= 0.005
    assert abs(op["av_gm_gds_V_V"] / dc_gain - 1) <= 0.15
    assert ac[10]["f3dB_Hz"] > ac[50]["f3dB_Hz"] > ac[100]["f3dB_Hz"] > 20 * TRANS_HZ
    assert z.real > 0
    span = summary["region_util_min_V"], summary["region_util_max_V"]
    transient = [transient_metrics(f"tran_{amp:g}mV", amp, ac[10], span) for amp in AMPS]
    for row in transient:
        row["lineal_y_en_region"] = row["lineal"] and row["entrada_en_region_DC"]
    csv_write(Path("transitorio_medidas.csv"), transient)
    fail_idx = next(i for i,row in enumerate(transient) if not row["lineal_y_en_region"])
    assert fail_idx > 0 and not any(row["lineal_y_en_region"] for row in transient[fail_idx:])
    linear = transient[fail_idx - 1]
    summary.update(**op, **ac[10], av_dc_V_V=dc_gain, rout_ac_ohm=z.real, vload_Q_V=(0 if "p" in devices else None),
                   max_amplitud_lineal_mV=linear["amplitud_mV"], primer_fallo_mV=transient[fail_idx]["amplitud_mV"],
                   excursion_lineal_pp_V=linear["vout_pp_V"], thd_max_lineal_pct=linear["thd_2_a_10_pct"],
                   thd_1mV_pct=next(row["thd_2_a_10_pct"] for row in transient if row["amplitud_mV"] == 1),
                   thd_50mV_pct=transient[-1]["thd_2_a_10_pct"])
    Path("resumen.json").write_text(json.dumps(summary, indent=2, ensure_ascii=False) + "\n")


if __name__ == "__main__":
    assert sys.argv[1] in ("CS_AMP", "CS_TRIODE_LOAD") and sys.argv[2] in ("pre", "post")
    main(sys.argv[1], sys.argv[2])
