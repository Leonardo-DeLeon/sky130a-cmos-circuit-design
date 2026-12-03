"""Caracteriza la fuente con estímulos externos y conserva los bancos ejecutados."""
import cmath
import json
import math
import os
from pathlib import Path
import re
import sys

from medicion import csv_write, read_data, run_spice

TOP = "CURRENT_SOURCE"
NOMINAL = 0.444
VOUT = 0.9
VDD = 1.8
PVT = (
    ("frio", "tt", -20, 1.8), ("caliente", "tt", 85, 1.8),
    ("vdd_baja", "tt", 27, 1.7), ("vdd_alta", "tt", 27, 1.9),
    ("ss", "ss", 27, 1.8), ("ff", "ff", 27, 1.8),
)
FIELDS = ("gm", "gds", "vgs", "vds", "vbs", "vth", "vdsat", "id")
ANALYSES = {
    "dc": "dc VCLAMP 0 {vdd} .001",
    "bias": "dc VBIAS 0 1.8 .001",
    "ac": "ac dec 40 1 10G",
    "gm_ac": "ac dec 10 1 1Meg",
    "tran": "tran .01n 140n 0 .02n",
}


def inputs(mode):
    source = Path(TOP + ".spice") if mode == "pre" else Path("fisico", TOP + "_RC_sim.spice")
    text = source.read_text()
    ports = re.search(r"^\.subckt CURRENT_SOURCE (.+)$", text, re.M)[1].lower().split()
    assert ports == ["vbias", "vout", "vdd", "gnd"]
    name, = re.findall(r"^(x\w+) .*?sky130_fd_pr__pfet_01v8\b", text, re.M | re.I)
    return source.resolve(strict=True), [f"@m.xdut.{name.lower()}.msky130_fd_pr__pfet_01v8[{k}]" for k in FIELDS]


def circuit(source, kind, vdd, vbias, corner, temp):
    lib = Path(os.environ["PDK_ROOT"], os.environ["PDK"], "libs.tech/ngspice/sky130.lib.spice")
    assert lib.is_file()
    bank = Path(f"{TOP}_{dict(dc='DC', bias='VBIAS', ac='ROUT', gm_ac='VBIAS', tran='TRAN')[kind]}.spice")
    lines = bank.read_text().splitlines()
    start = next(i for i,line in enumerate(lines) if line.lower().startswith(".subckt "))
    end = next(i for i,line in enumerate(lines[start:], start) if line.lower().startswith(".ends"))
    body = lines[1:start] + lines[end+1:]
    body = [line for line in body if not line.lower().startswith(("*", ".end", ".dc", ".ac", ".tran"))]
    replacements = {"VDD": f"VDD VDD 0 {vdd} AC 0", ".lib": f'.lib "{lib}" {corner}', ".temp": f".temp {temp}"}
    if kind != "tran":
        replacements["VBIAS"] = f"VBIAS VBIAS 0 {vbias} AC {int(kind == 'gm_ac')}"
    for key, value in replacements.items():
        idx, = [i for i,line in enumerate(body) if line.split() and line.split()[0].lower() == key.lower()]
        body[idx] = value
    assert any(line.lower() == "xdut vbias vout vdd 0 current_source" for line in body), body
    assert not any(line.lower().startswith((".control", ".include")) for line in body)
    return "\n".join([f"Actividad 31 {kind}", f'.include "{source}"', *body])


def simulate(mode, name, kind, vdd=VDD, vbias=NOMINAL, corner="tt", temp=27):
    source, params = inputs(mode)
    dc = ["v(vout)", "v(vbias)", "v(vdd)", "i(vclamp)", "i(vdd)", *params]
    vectors = {
        "dc": dc, "bias": dc, "ac": ["v(vout)", "i(lfeed)"], "gm_ac": ["i(vclamp)"],
        "tran": ["v(vout)", "v(vbias)", "v(rset)", "i(vio)", "i(vcap)", "i(vdd)", params[-1], params[3], params[6]],
    }[kind]
    commands = [ANALYSES[kind].format(vdd=vdd)]
    if kind in ("dc", "bias"):
        commands = ["op", f"wrdata {name}_op.tsv " + " ".join(vectors), *commands]
    if kind == "ac":
        commands = ["op", f"wrdata {name}_op.tsv v(vout) v(vbias) v(vdd)", *commands]
    commands += [f"wrdata {name}.tsv " + " ".join(vectors), "set filetype=binary", f"write {name}.raw"]
    saves = vectors + (["v(vbias)", "v(vdd)"] if kind == "ac" else [])
    run_spice(name, circuit(source, kind, vdd, vbias, corner, temp), commands, saves, Path("../comandos.log"))
    if kind in ("dc", "bias", "ac"):
        op, = read_data(name+"_op.tsv", 4 if kind == "ac" else 1+len(vectors), points=1)
        assert max(abs(op[1]-VOUT), abs(op[2]-vbias), abs(op[3]-vdd)) < 1e-8
    return read_data(name + ".tsv", 1 + len(vectors) * (2 if kind in ("ac", "gm_ac") else 1))


def cross(x1, y1, x2, y2, target):
    return x1 + (x2-x1) * (target-y1) / (y2-y1)


def bounds(xs, vals, center, margin):
    target = vals[center]
    limits = (target*(1-margin), target*(1+margin))
    ends = []
    for direction in (-1, 1):
        idx = center
        while 0 <= idx+direction < len(xs) and limits[0] <= vals[idx+direction] <= limits[1]:
            idx += direction
        adj = idx+direction
        if 0 <= adj < len(xs):
            limit = limits[int(vals[adj] > limits[1])]
            ends.append(cross(xs[idx], vals[idx], xs[adj], vals[adj], limit))
        else:
            ends.append(xs[idx])
    return ends


def dc_metrics(rows, vdd, vbias):
    assert len(rows) == round(vdd/.001)+1
    for k,r in enumerate(rows):
        assert max(abs(r[0]-k*.001), abs(r[1]-k*.001), abs(r[2]-vbias), abs(r[3]-vdd)) < 1e-8
    idx = round(VOUT/.001)
    _,_,_,_,i,isupply,gm,gds,vgs,vds,vbs,vth,vdsat,ids = rows[idx]
    vs = [r[1] for r in rows]
    io = [r[4] for r in rows]
    sat = [r[9]-r[12] for r in rows]
    vsat, = [cross(vs[k], sat[k], vs[k+1], sat[k+1], 0.)
             for k in range(len(rows)-1) if sat[k]>0>=sat[k+1]]
    assert 0 < vsat < vdd and sat[idx] > 0
    assert abs(rows[0][4]) > i and abs(rows[-1][4]) < i*0.01
    assert abs(i+isupply) < 3e-8 and gds > 0 and i > 0
    issat = [r[4] for r in rows if r[1] <= vsat]
    p_device = (vdd-VOUT)*i
    return dict(iout_A=i, isupply_A=-isupply, p_VDD_W=-vdd*isupply, gm_BSIM_S=gm,
                gds_BSIM_S=gds, ro_gds_ohm=1/gds, ro_DC_ohm=-(vs[idx+1]-vs[idx-1])/(io[idx+1]-io[idx-1]),
                vsg_int_V=vgs, vsd_int_V=vds, vsb_int_V=vbs, vth_mag_BSIM_V=vth,
                vdsat_mag_BSIM_V=vdsat, id_conduccion_A=ids, margen_sat_V=vds-vdsat,
                vout_max_sat_V=vsat, headroom_sat_V=vdd-vsat,
                intervalo_1pct_V=bounds(vs,io,idx,.01), intervalo_5pct_V=bounds(vs,io,idx,.05),
                corriente_extremos_A=[io[0],io[-1]], varia_total_sobre_nominal_pct=100*(max(io)-min(io))/i,
                varia_en_saturacion_pct=100*(max(issat)-min(issat))/i, p_DUT_aprox_W=p_device)


def write_dc(name, rows):
    cols="barrido_V VOUT_V VBIAS_V VDD_V IOUT_A IVDD_A gm_S gds_S VSG_int_V VSD_int_V VSB_int_V Vth_mag_V Vdsat_mag_V ID_conduccion_A".split()
    csv_write(Path(name + ".csv"), [dict(zip(cols, r), region=(
        "saturacion" if r[9]>=r[12] else "triodo") if r[8] > r[11] else "inversion_debil_o_corte") for r in rows])


def transient(rows, nominal_dc):
    assert rows[0][0] == 0 and abs(rows[-1][0]-140e-9)<1e-15
    assert all(b[0] > a[0] for a,b in zip(rows,rows[1:]))
    assert all(0 <= r[1] <= VDD+1e-7 and r[3] > 0 for r in rows)
    cols="tiempo_s VOUT_V VBIAS_V RLOAD_ohm IOUT_A ICLOAD_A IVDD_A ID_BSIM_A VSD_int_V Vdsat_int_V".split()
    csv_write(Path("tran.csv"), [dict(zip(cols,r), ILOAD_A=r[1]/r[3], sat=r[8]-r[9]) for r in rows])
    nominal = rows[0][4]
    kcl = max(abs(r[4]-r[5]-r[1]/r[3]) for r in rows)
    assert kcl < 2e-9
    segments = []
    for label, start in (("inicial",0),("aumentar_corriente",20),("restaurar_bias",40),
                         ("carga_45k",60),("carga_75k",80),("fuera_cumplimiento",100),("recuperacion",120)):
        win = [r for r in rows if (start+0.2)*1e-9 <= r[0] <= (start+20)*1e-9]
        tail = [r for r in win if r[0] >= (start+18)*1e-9]
        avg = [sum(r[k] for r in tail)/len(tail) for k in range(len(cols))]
        good = lambda r: abs(r[4]-avg[4]) <= .01*abs(avg[4]) and abs(r[1]-avg[1]) <= .01*abs(avg[1])
        assert all(good(r) for r in tail)
        last = max((j for j,r in enumerate(win) if not good(r)), default=-1)
        segments.append(dict(evento=label,VOUT_V=avg[1], VBIAS_V=avg[2], RLOAD_ohm=avg[3],
                             IOUT_A=avg[4], ID_BSIM_A=avg[7], ID_carga_A=avg[1]/avg[3],
                             delta_nominal_DC_pct=100*(avg[4]/nominal_dc-1), margen_sat_V=avg[8]-avg[9],
                             pico_abs_ICLOAD_A=max(abs(r[5]) for r in win),
                             pico_abs_IOUT_menos_ID_A=max(abs(r[4]-r[7]) for r in win),
                             t_asent_ns=max(0.,win[last+1][0]*1e9-start-.2)))
    assert all(abs(s["delta_nominal_DC_pct"]) < 5 and s["margen_sat_V"] > 0 for s in
               (segments[0], *segments[2:5],segments[-1]))
    assert segments[1]["IOUT_A"] > nominal * 1.20
    assert segments[-2]["delta_nominal_DC_pct"] < -20 and segments[-2]["margen_sat_V"] < 0
    csv_write(Path("transitorios_medidas.csv"), segments)
    return dict(kcl_error_A=kcl, eventos=segments)


def main(mode):
    root = Path.cwd()
    (root/mode).mkdir()
    for filename in (TOP+"_DC.spice", TOP+"_VBIAS.spice", TOP+"_ROUT.spice", TOP+"_TRAN.spice", TOP+".spice"):
        (root/mode/filename).symlink_to(Path("..")/filename)
    if mode == "post":
        (root/mode/"fisico").symlink_to("../fisico", target_is_directory=True)
    os.chdir(root/mode)
    curves = {}
    for bias in (.394, NOMINAL, .494):
        tag = f"dc_{round(bias*1000)}mV"
        points = simulate(mode, tag, "dc", vbias=bias)
        write_dc(tag, points)
        curves[str(bias)] = dc_metrics(points,VDD,bias)
    nominal = curves[str(NOMINAL)]
    assert 10e-6 < nominal["iout_A"] < 20e-6
    assert curves["0.394"]["iout_A"] > nominal["iout_A"] > curves["0.494"]["iout_A"]
    bias_points = simulate(mode, "bias", "bias")
    assert len(bias_points)==1801
    for k,r in enumerate(bias_points):
        assert max(abs(r[0]-k*.001), abs(r[1]-VOUT), abs(r[2]-k*.001),abs(r[3]-VDD)) < 1e-8
    write_dc("bias", bias_points)
    ib = round(NOMINAL/.001)
    nominal["dIOUT_dVBIAS_DC_S"] = (bias_points[ib+1][4]-bias_points[ib-1][4])/(2*.001)
    assert abs(bias_points[ib][4]-nominal["iout_A"]) < 1e-10
    data = []
    for f, vr,vi,ir,ii in simulate(mode, "zout", "ac"):
        z = complex(vr,vi)/1e-6
        branch = -complex(ir,ii)/complex(vr,vi)
        zout = 1/(1/z-branch)
        data.append(dict(f_Hz=f, Z_cargada_ohm=abs(z), Z_desembebida_ohm=abs(zout),
                         fase_deg=math.degrees(cmath.phase(zout)), re_Z_ohm=zout.real, im_Z_ohm=zout.imag))
    assert len(data)==401 and data[0]["f_Hz"] == 1
    csv_write(Path("zout.csv"),data)
    nominal["ro_AC_ohm"] = data[0]["Z_desembebida_ohm"]
    nominal["dIOUT_dVBIAS_AC_S"] = simulate(mode, "gm_ac", "gm_ac")[0][1]
    nominal["zout_1MHz_ohm"] = min(data,key=lambda d: abs(d["f_Hz"]-1e6))["Z_desembebida_ohm"]
    nominal["zout_100MHz_ohm"] = min(data,key=lambda d: abs(d["f_Hz"]-1e8))["Z_desembebida_ohm"]
    for route in ("ro_AC_ohm","ro_gds_ohm"):
        assert abs(nominal[route]/nominal["ro_DC_ohm"]-1) < .015, nominal
    for route in ("dIOUT_dVBIAS_AC_S","gm_BSIM_S"):
        assert abs(abs(nominal[route]/nominal["dIOUT_dVBIAS_DC_S"])-1) < .015
    nominal["transitorio"] = transient(simulate(mode, "tran", "tran"), nominal["iout_A"])
    pvt = []
    for tag, corner, temp, vdd in (("nominal", "tt", 27, 1.8), *PVT):
        if tag == "nominal":
            result = nominal
        else:
            points = simulate(mode, f"pvt_{tag}", "dc", vdd=vdd, corner=corner, temp=temp)
            write_dc(f"pvt_{tag}", points)
            result = dc_metrics(points,vdd,NOMINAL)
        pvt.append(dict(caso=tag, esquina=corner, T_C=temp, VDD_V=vdd, VBIAS_V=NOMINAL, VOUT_nom_V=VOUT,
                        **{k:result[k] for k in ("iout_A", "ro_DC_ohm", "headroom_sat_V", "vout_max_sat_V")}))
    nominal["dIOUT_dVDD_secante_S"] = (pvt[4]["iout_A"]-pvt[3]["iout_A"])/.2
    csv_write(Path("pvt.csv"),pvt)
    Path("medidas.json").write_text(json.dumps(dict(nominal=nominal, polarizaciones=curves), indent=2)+"\n")


if __name__ == "__main__":
    main(sys.argv[1])
