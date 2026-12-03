"""Caracteriza el mismo banco Xschem con el DUT esquemático y con la extracción RC."""
import json
import math
import os
from pathlib import Path
import re
import sys

from medicion_etapa18 import (INJECT_A, TRANS_HZ, ac_metrics, csv_write, interpolate,
                             read_ac, read_data, run_spice, transient_metrics)

TOP = "SOURCE_FOLLOWER"
MODEL = "sky130_fd_pr__nfet_01v8"
PORTS = {"vin": "VIN", "vout": "VOUT", "vdd": "VDD", "gnd": "0", "vbias": "VBIAS"}
FIELDS = ("gm", "gmbs", "gds", "vgs", "vbs", "vds", "vth", "vdsat", "id")
DYNAMIC = ("vgs", "vth", "vds", "vdsat")
VDD = 1.8
VIN_Q = 1.35
BIAS_Q = .75
LOADS = (10, 50, 100)
BIASES = (.68, .72, BIAS_Q, .78, .82)
AMPS = (1, 10, 50, 100, 200, 280, 320, 360, 400, 450)
SAT_MARGIN = .03
OVERDRIVE = .02
MIN_GAIN = .80
RL = 100000
STEP_UA = 2


def subckt_netlist(text):
    match = re.search(r"^\.subckt " + TOP + r" ([^\n]+)\n(.*?)^\.ends[^\n]*\n",
                      text, re.M | re.S | re.I)
    assert match, TOP
    ports = match[1].lower().split()
    assert len(ports) == len(PORTS) and set(ports) == set(PORTS)
    return match, ports


def prepare(bank, post):
    expected_lib = ".lib " + os.path.join(os.environ.get("PDK_ROOT", "/usr/local/share/pdk"), "sky130A", "libs.tech/ngspice/sky130.lib.spice") + " tt"
    assert bank.count(expected_lib) == bank.count(".lib ") == 1
    assert not re.search(r"^\s*\.(include|control|shell)\b", bank, re.M | re.I)
    bank = re.sub(r"^\.(op|dc|ac|tran|end)\b[^\n]*\n", "", bank, flags=re.M | re.I)
    original, pins = subckt_netlist(bank)
    instance = re.search(r"^xdut (.*?) " + TOP + "$", bank, re.M | re.I)
    assert instance and instance[1].lower().split() == [PORTS[p].lower() for p in pins]
    text = original[2]
    if post:
        rc = Path(f"../fisico/{TOP}_RC_sim.spice").resolve(strict=True)
        extracted, pins = subckt_netlist(rc.read_text())
        text = extracted[2]
        bank = bank.replace(original[0], "").replace(
            instance[0], "xDUT " + " ".join(PORTS[p] for p in pins) + " " + TOP)
        bank += f'\n.include "{rc}"\n'
    # Los tamaños son distintos y permiten identificar M1 y M2 aun si Magic
    # renombra las instancias o segmenta las puertas con resistencia.
    devs = {}
    for line in text.lower().splitlines():
        tokens = line.split()
        if tokens and tokens[0].startswith("x") and len(tokens) > 6 and tokens[5] == MODEL:
            length = float(next(token[2:] for token in tokens[6:] if token.startswith("l=")))
            devs[{0.5: "m1", 1.0: "m2"}[length]] = tokens[0]
    assert set(devs) == {"m1", "m2"}
    vectors = {f"{mos}_{field}": f"@m.xdut.{devs[mos]}.m{MODEL}[{field}]"
               for mos in ("m1", "m2") for field in FIELDS}
    return bank + "\n.param IAC=0\nIINJECT 0 VOUT DC 0 AC 'IAC'\n", vectors


def device_values(vectors, data):
    row = dict(zip(vectors, data))
    for mos in ("m1", "m2"):
        overdrive = row[f"{mos}_vgs"] - row[f"{mos}_vth"]
        margin = row[f"{mos}_vds"] - row[f"{mos}_vdsat"]
        row[f"{mos}_sobreumbral_V"] = overdrive
        row[f"{mos}_margen_sat_V"] = margin
        row[f"{mos}_region"] = ("bajo umbral" if overdrive <= 0 else
                                 "triodo" if margin < 0 else "saturación")
    return row


def verify_voltage(actual, expected, context):
    if not math.isclose(actual, expected, abs_tol=1e-8, rel_tol=0):
        raise ValueError(f"{context}: tensión solicitada {expected:.12g} V, real {actual:.12g} V")


def scan_dc(circuit, vectors, saves, history):
    bias_tags = [(bias, "dc" if bias == BIAS_Q else f"dc_vbias_{bias:.2f}") for bias in BIASES]
    commands = []
    for bias, tag in bias_tags:
        commands += [f"alterparam VP={bias}", "reset", "dc VIN 0 1.8 0.001",
                     f"wrdata {tag}.tsv v(vin) v(vbias) v(vout) i(vvdd) i(vin) " + " ".join(vectors.values())]
        if bias == BIAS_Q:
            commands += ["write dc.raw v(vin) v(vbias) v(vout) i(vvdd) i(vin) " + " ".join(vectors.values())]
        commands += ["destroy all"]
    run_spice("banco_dc", circuit, commands, saves, history)
    summaries = []
    nominal = None
    for bias, tag in bias_tags:
        data = read_data(tag + ".tsv", 6 + len(vectors), 1801)
        rows = []
        for i, (sweep, vin, vbias, out, ivdd, ivin, *devs) in enumerate(data):
            verify_voltage(sweep, i / 1000, f"{tag}[{i}] barrido")
            verify_voltage(vin, i / 1000, f"{tag}[{i}] VIN")
            verify_voltage(vbias, bias, f"{tag}[{i}] VBIAS")
            low, high = data[max(i-1, 0)], data[min(i+1, len(data)-1)]
            slope = (high[3] - low[3]) / (high[1] - low[1])
            params = device_values(vectors, devs)
            useful = slope >= MIN_GAIN and all(
                params[f"{mos}_sobreumbral_V"] >= OVERDRIVE and
                params[f"{mos}_margen_sat_V"] >= SAT_MARGIN for mos in ("m1", "m2"))
            rows.append(dict(vin_solicitado_V=i/1000, vin_V=vin, vbias_V=vbias, vout_V=out,
                             idd_A=-ivdd, iin_A=-ivin, av_diferencial_V_V=slope, util=useful, **params))
        csv_write(Path(tag + ".csv"), rows)
        q = rows[round(VIN_Q*1000)]
        inds = [i for i, row in enumerate(rows) if row["util"]]
        summary = dict(vbias_V=bias, idd_Q_A=q["idd_A"], vout_Q_V=q["vout_V"], puntos_utiles=len(inds),
                       region_util_min_V=None, region_util_max_V=None, vout_util_min_V=None,
                       vout_util_max_V=None, excursion_dc_pp_V=None)
        if inds:
            assert inds[-1] - inds[0] + 1 == len(inds), (tag, "intervalo útil discontinuo")
            first, last = rows[inds[0]], rows[inds[-1]]
            summary.update(region_util_min_V=first["vin_V"], region_util_max_V=last["vin_V"],
                           vout_util_min_V=first["vout_V"], vout_util_max_V=last["vout_V"],
                           excursion_dc_pp_V=last["vout_V"]-first["vout_V"])
        if bias == BIAS_Q:
            assert q["util"]
            nominal = summary.copy(), q
        summaries.append(summary)
    csv_write(Path("barrido_vbias.csv"), summaries)
    return nominal


def op_controls(tag, vectors):
    return ["op", "show", "setscale v(vin)",
            f"wrdata {tag}.tsv v(vbias) v(vout) i(vvdd) i(vin) " + " ".join(vectors.values()),
            f"write {tag}.raw v(vin) v(vbias) v(vout) i(vvdd) i(vin) " + " ".join(vectors.values()),
            "destroy all"]


def op_metrics(tag, vectors, load_ohm=math.inf):
    (vin, bias, out, ivdd, ivin, *data), = read_data(tag + ".tsv", 5 + len(vectors), 1)
    verify_voltage(vin, VIN_Q, tag + " VIN")
    verify_voltage(bias, BIAS_Q, tag + " VBIAS")
    p = device_values(vectors, data)
    gm1, gmb1, gds1, gds2 = (p[k] for k in ("m1_gm", "m1_gmbs", "m1_gds", "m2_gds"))
    g = gm1 + gmb1 + gds1 + gds2 + 1/load_ohm
    assert gm1 > 0 and gmb1 > 0 and all(p[f"{m}_region"] == "saturación" for m in ("m1", "m2"))
    return dict(vin_Q_V=vin, vbias_Q_V=bias, vout_Q_V=out, offset_dc_V=vin-out, idd_A=-ivdd,
                iin_dc_A=-ivin, potencia_W=-ivdd*VDD, av_bsim_V_V=gm1/g, rout_bsim_ohm=1/g,
                av_sin_gmb_V_V=gm1/(g-gmb1), **p)


def ac_controls(tag):
    return ["ac dec 100 1k 100G", "let h = v(vout)/v(vin)", f"wrdata {tag}.tsv h",
            f"write {tag}.raw v(vin) v(vout) h i(vin)", "destroy all"]


def responses(circuit, vectors, saves, history):
    commands = op_controls("op", vectors)
    for load in LOADS:
        tag = f"ac_{load}f"
        commands += [f"alterparam CL={load}f", "reset", "ac dec 100 1k 100G",
                     "let h = v(vout)/v(vin)", f"wrdata {tag}.tsv h",
                     f"write {tag}.raw v(vin) v(vout) h i(vin)"]
        if load == 10:
            commands += ["let yin = -i(vin)/v(vin)", "wrdata yin.tsv yin"]
        commands += ["destroy all"]
    commands += ["alterparam CL=10f", "alterparam VAC=0", f"alterparam IAC={INJECT_A}", "reset",
                 "ac dec 100 1k 100G", f"let z = v(vout)/{INJECT_A}", "wrdata rout.tsv z",
                 "wrdata rout_vin.tsv v(vin)", "write rout.raw v(vin) v(vout) z", "destroy all"]
    run_spice("banco_ac", circuit, commands, saves, history)
    op = op_metrics("op", vectors)
    ac = {load: ac_metrics(f"ac_{load}f") for load in LOADS}
    csv_write(Path("ac_medidas.csv"), [dict(carga_fF=load, **ac[load]) for load in LOADS])
    for load, result in ac.items():
        band = [(f, h) for f, h in read_ac(f"ac_{load}f") if f <= result["f3dB_Hz"]]
        assert abs(result["fase_bf_deg"]) < 1 and all(h.real > 0 for _, h in band)
    z = read_ac("rout")[0][1]
    assert all(abs(h) <= 1e-12 for _, h in read_ac("rout_vin"))
    y = next(y for f, y in read_ac("yin") if math.isclose(f, TRANS_HZ, rel_tol=1e-9))
    assert z.real > 0 and y.imag > 0 and 0 < ac[10]["av_bf_V_V"] < 1
    assert ac[10]["f3dB_Hz"] > ac[50]["f3dB_Hz"] > ac[100]["f3dB_Hz"] > 20 * TRANS_HZ
    op.update(**ac[10], rout_ac_ohm=z.real, rin_abs_1MHz_ohm=1/abs(y),
              cin_1MHz_F=y.imag/(2*math.pi*TRANS_HZ), rin_ac_conductancia_1MHz_S=y.real)
    return op, ac


def resistive(circuit, vectors, saves, history, op):
    # La referencia se fija a la salida en vacío de cada modelo. Como fuente
    # ideal queda a tierra AC. Permite separar la carga incremental del cambio DC.
    circuit += f"\n.param VR=0\nVREF RREF 0 'VR'\nRLOAD VOUT RREF {RL}\n"
    commands = op_controls("rl_tierra_op", vectors) + ac_controls("rl_tierra")
    commands += [f"alterparam VR={op['vout_Q_V']:.15g}", "reset"]
    commands += op_controls("rl_compensada_op", vectors) + ac_controls("rl_compensada")
    run_spice("banco_carga_resistiva", circuit, commands, saves, history)
    cases = {}
    for case in ("rl_tierra", "rl_compensada"):
        point = op_metrics(case + "_op", vectors, RL)
        a = ac_metrics(case)
        assert abs(a["av_bf_V_V"]/point["av_bsim_V_V"]-1) < .03
        cases[case] = dict(carga_ohm=RL, **point, **a)
    assert abs(cases["rl_compensada"]["vout_Q_V"]-op["vout_Q_V"]) <= 1e-8
    assert cases["rl_tierra"]["vout_Q_V"] < op["vout_Q_V"]
    assert cases["rl_compensada"]["av_bf_V_V"] < op["av_bf_V_V"]
    return cases


def transients(circuit, vectors, saves, history, ac, dc):
    dyn_keys = [f"{m}_{f}" for m in ("m1", "m2") for f in DYNAMIC]
    dyn = " ".join(vectors[key] for key in dyn_keys)
    commands = []
    cases = [(a, VIN_Q, f"tran_{a:g}mV") for a in AMPS] + [(550, 1.20, "tran_sobrecarga")]
    for a, center, tag in cases:
        commands += [f"alterparam VB={center}", f"alterparam VA={a/1000}", "reset", "tran 1n 8u 0 1n",
                     f"write {tag}.raw v(vin) v(vout) i(vvdd) {dyn}",
                     f"linearize v(vin) v(vout) {dyn}",
                     f"wrdata {tag}.tsv v(vin) v(vout)", f"wrdata {tag}_bsim.tsv {dyn}", "destroy all"]
    run_spice("banco_transitorio", circuit, commands, saves, history)
    span = dc["region_util_min_V"], dc["region_util_max_V"]
    rows = []
    for a, center, tag in cases:
        osc = transient_metrics(tag, a, ac, span)
        osc["vin_centro_V"] = center
        osc["caso"] = tag
        samples = [r for r in read_data(tag + "_bsim.tsv", 1 + len(dyn_keys)) if 2.9999e-6 <= r[0] < 6.9999e-6]
        assert len(samples) == 4000
        osc["offset_promedio_V"] = sum(vin-vout for t, vin, vout in read_data(tag + ".tsv", 3)
                                      if 2.9999e-6 <= t < 6.9999e-6)/len(samples)
        for m, ix in (("m1", 1), ("m2", 5)):
            osc[f"{m}_margen_sat_min_V"] = min(s[ix+2]-s[ix+3] for s in samples)
            osc[f"{m}_sobreumbral_min_V"] = min(s[ix]-s[ix+1] for s in samples)
            osc[f"{m}_muestras_triodo"] = sum(s[ix]>s[ix+1] and s[ix+2]<s[ix+3] for s in samples)
        osc["cumple"] = osc["lineal"] and osc["entrada_en_region_DC"] and all(
            osc[f"{m}_margen_sat_min_V"] >= SAT_MARGIN and osc[f"{m}_sobreumbral_min_V"] >= OVERDRIVE
            for m in ("m1", "m2"))
        rows.append(osc)
    csv_write(Path("transitorio_medidas.csv"), rows)
    nominal, overload = rows[:-1], rows[-1]
    assert nominal[0]["cumple"] and not overload["cumple"] and overload["m2_muestras_triodo"] > 0
    return dict(mayor_ensayo_util=max((r for r in nominal if r["cumple"]), key=lambda r: r["amplitud_mV"]),
                primer_fallo_nominal=next((r for r in nominal if not r["cumple"]), None),
                sobrecarga=overload)


def step_load(circuit, saves, history):
    circuit += f"\nISTEP VOUT 0 PULSE(0 {STEP_UA}u 20n 500p 500p 40n 100n)\n"
    controls = ["alterparam VA=0", "reset", "tran 20p 100n 0 20p",
                "write carga_escalon.raw v(vin) v(vout) i(vvdd)",
                "linearize v(vout) i(vvdd)", "wrdata carga_escalon.tsv v(vout) i(vvdd)", "destroy all"]
    run_spice("banco_escalon_carga", circuit, controls, saves, history)
    samples = read_data("carga_escalon.tsv", 3)
    before = next(o for t,o,_ in samples if t >= 19e-9)
    loaded = next(o for t,o,_ in samples if t >= 59e-9)
    after = next(o for t,o,_ in samples if t >= 99e-9)
    assert loaded < before and abs(after-before) < 1e-6
    return dict(carga_agregada_A=STEP_UA*1e-6, vout_antes_V=before, vout_carga_V=loaded,
                vout_despues_V=after, delta_vout_V=loaded-before,
                rout_incremental_ohm=(before-loaded)/(STEP_UA*1e-6))


def main(mode):
    assert mode in ("pre", "post")
    history = Path("comandos.log").resolve()
    bank = Path(TOP + "_TEST.spice").read_text()
    Path(mode).mkdir()
    os.chdir(mode)
    circuit, vectors = prepare(bank, mode == "post")
    saves = ["v(vin)", "v(vout)", "v(vbias)", "i(vvdd)", "i(vin)", *vectors.values()]
    dc, point = scan_dc(circuit, vectors, saves, history)
    op, ac = responses(circuit, vectors, saves, history)
    gain = point["av_diferencial_V_V"]
    assert abs(point["vout_V"] - op["vout_Q_V"]) <= 2e-6
    assert abs(gain/op["av_bf_V_V"]-1) <= .005
    assert abs(op["av_bsim_V_V"]/op["av_bf_V_V"]-1) <= .03
    assert abs(op["rout_bsim_ohm"]/op["rout_ac_ohm"]-1) <= .03
    op["av_dc_V_V"] = gain
    data = dict(dc=dc, op=op, ac=ac, carga_resistiva=resistive(circuit, vectors, saves, history, op),
                transitorio=transients(circuit, vectors, saves, history, op, dc),
                carga_escalon=step_load(circuit, saves, history))
    Path("resumen.json").write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n")


if __name__ == "__main__":
    main(sys.argv[1])
