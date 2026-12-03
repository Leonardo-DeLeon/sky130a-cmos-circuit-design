"""Ensayos comparables de ganancia, polarización, estabilidad y transitorio."""
import os
import argparse
from concurrent.futures import ThreadPoolExecutor
import csv
import json
from pathlib import Path
import re
import subprocess

import numpy as np

from verificar_rc import parse, device


TOP = "OPAMP_2STAGE"
PDK_MODEL = os.path.join(os.environ.get("PDK_ROOT", "/usr/local/share/pdk"), "sky130A", "libs.tech/ngspice/sky130.lib.spice")
PORTS = "vinp vinn vout vdd 0 iref"
V_IN = 1.03
LOADS = (10, 100, 1000)
FIELDS = ("id", "gm", "gmbs", "gds", "vth", "vdsat", "vgs", "vds")
NODE = ["v(vinp)", "v(vinn)", "v(vout)", "v(xdut.n1)", "v(xdut.nx)",
        "v(xdut.tail)", "v(iref)", "i(vdd)"]
PVT = (("ss", 1.71, 85), ("ff", 1.89, 0), ("tt", 1.65, 85))


def table(path, columns, arrays):
    with path.open("w") as file:
        writer = csv.writer(file)
        writer.writerow(columns)
        writer.writerows(np.column_stack(arrays))


def json_save(path, data):
    path.write_text(json.dumps(data, indent=2, allow_nan=False) + "\n")


def find_crossings(x, y, target, aux):
    result = []
    for i in np.flatnonzero((y[:-1] < target) != (y[1:] < target)):
        frac = (target-y[i])/(y[i+1]-y[i])
        result.append(dict(hz=float(10**(np.log10(x[i])+frac*np.log10(x[i+1]/x[i]))),
                           aux=float(aux[i]+frac*(aux[i+1]-aux[i])),
                           descendente=bool(y[i+1]<y[i])))
    return result


def ac_metrics(f, z, loop=False):
    mag = 20*np.log10(np.maximum(abs(z), 1e-30))
    phase = np.rad2deg(np.unwrap(np.angle(z)))
    crosses = find_crossings(f, mag, 0, phase)
    unity = next((c["hz"] for c in crosses if c["descendente"]), None)
    p3 = find_crossings(f, mag, mag[0]-3.01029995664, phase)
    phase_crosses = []
    for p in range(-180, int(np.floor(min(phase)))-1, -360):
        phase_crosses += find_crossings(f, phase, p, mag)
    result = dict(ganancia_vv=float(abs(z[0])), ganancia_db=float(mag[0]),
                  fase_inicio_deg=float(phase[0]), bw_hz=p3[0]["hz"] if p3 else None,
                  ugb_hz=unity, cruces_0db=crosses)
    if loop:
        result.update(margen_fase_deg=min((180+c["aux"] for c in crosses), default=None),
                      margen_ganancia_db=min((-c["aux"] for c in phase_crosses), default=None),
                      cruces_fase=phase_crosses)
    return result, mag, phase


def crossing_linear(x, y, target, ascending):
    i = np.flatnonzero((y[:-1]<target) & (y[1:]>=target) if ascending else
                       (y[:-1]>target) & (y[1:]<=target))[0]
    return float(x[i]+(x[i+1]-x[i])*(target-y[i])/(y[i+1]-y[i]))


def window_range(v, test, center):
    i = int(np.argmin(abs(v-center)))
    if not test[i]:
        return None
    a = b = i
    while a > 0 and test[a-1]:
        a -= 1
    while b < len(v)-1 and test[b+1]:
        b += 1
    return [float(v[a]), float(v[b])]


class Characterization:
    def __init__(self, run_path, mode):
        self.work = run_path/mode
        self.work.mkdir()
        self.mode = mode
        ref = run_path/f"{TOP}.spice"
        if mode == "pre":
            self.model = ref
            self.parts = {row[0].lower(): dict(element=row[0].lower(), model=device(row)[1])
                          for row in parse(ref.read_text())[1]}
        else:
            self.model = run_path/"fisico"/f"{TOP}_RC_sim.spice"
            self.parts = json.loads((run_path/"fisico"/"cotejo_rc.json").read_text())["correspondencia"]
        self.mos = {k: v for k, v in self.parts.items() if "fet" in v["model"]}
        self.vectors = {k: [f"@m.xdut.{v['element']}.m{v['model']}[{field}]" for field in FIELDS]
                        for k, v in self.mos.items()}
        self.bsim = [v for names in self.vectors.values() for v in names]

    def run(self, name, stimuli, control, condition=("tt", 1.8, 27),
            *, mos=False, model=None, supply="0", load=100, nodeset=False, extra=""):
        corner, vdd, temp = condition
        spice = self.work/f"{name}.spice"
        include = self.model if model is None else model
        save = "save all " + " ".join(self.bsim) if mos else "save " + " ".join(NODE)
        header = (
            f"{TOP} {self.mode} {name}\n.lib {PDK_MODEL} {corner}\n.include \"{include}\"\n"
            f".temp {temp}\n.options klu reltol=1e-6 abstol=1e-15 vntol=1e-9\n"
            f"VDD vdd 0 DC {vdd} AC {supply}\nIREF vdd iref 4u\nCL vout 0 {load}f\n"
            f"XDUT {PORTS} {TOP}\n{stimuli}\n{extra}\n")
        if nodeset:
            header += ".nodeset v(vout)=1.03 v(xdut.n1)=0.64 v(xdut.tail)=0.3\n"
        spice.write_text(header + ".control\nset noaskquit\nset wr_singlescale\nset wr_vecnames\n"
                         f"set numdgt=13\n{save}\n{control}\nquit\n.endc\n.end\n")
        with (self.work/f"{name}.log").open("w") as file:
            command = [os.environ.get("SKY130_NGSPICE", "ngspice"), "-n", "-b", spice.name]
            file.write(f"CWD={self.work}\nCOMANDO={' '.join(command)}\n")
            file.flush()
            code = subprocess.run(command, cwd=self.work, stdout=file, stderr=subprocess.STDOUT).returncode
            file.write(f"EXIT={code}\n")
        log = (self.work/f"{name}.log").read_text()
        if code or re.search(r"(^Error:|analysis aborted|simulation interrupted|no such vector|timestep too small)", log, re.I|re.M):
            raise RuntimeError(f"Falló {spice}: {(self.work/f'{name}.log')}")
        return log

    @staticmethod
    def export(name, vectors, *, raw=False):
        joined = " ".join(vectors)
        raw_cmd = f"\nwrite {name}.raw {joined}" if raw else ""
        return f"wrdata {name}.tsv {joined}{raw_cmd}"

    def data(self, name):
        return np.loadtxt(self.work/f"{name}.tsv", skiprows=1, ndmin=2)

    def read_ac(self, name, cols):
        t = self.data(name)
        assert t.shape[1] == 1 + 2*len(cols) and np.all(t[:, 0] > 0)
        columns = [t[:,0]]
        for i in range(len(cols)):
            columns += [t[:,2*i+1], t[:,2*i+2]]
        table(self.work/f"{name}_complejo.csv", ["f_Hz", *[f"{col}_{q}" for col in cols for q in ("re", "im")]], columns)
        return t[:,0], [t[:,2*i+1]+1j*t[:,2*i+2] for i in range(len(cols))]

    def op(self, values):
        summary = dict(zip(("vinp_v","vinn_v","vout_v","n1_v","nx_v","tail_v","vref_v","ivdd_a"), map(float, values[:8])))
        rows = {}
        for i, name in enumerate(self.mos):
            props = dict(zip(FIELDS, map(float, values[8+i*len(FIELDS):8+(i+1)*len(FIELDS)])))
            props["margen_v"] = abs(props["vds"])-abs(props["vdsat"])
            rows[name] = props
        summary["ivdd_a"] *= -1
        summary["mos"] = rows
        summary["margen_min_v"] = min(x["margen_v"] for x in rows.values())
        summary["error_vinp_menos_vinn_v"] = summary["vinp_v"]-summary["vinn_v"]
        return summary

    def loop(self, name, condition=("tt", 1.8, 27), *, model=None, loads=LOADS, detail=False):
        loop = "let tg = -v(vout)/v(vinn)"
        cmds = ["op", self.export(f"{name}_op", NODE+self.bsim, raw=detail)]
        for cl in loads:
            tag = f"{name}_{cl}f"
            cmds += [f"alter CL {cl}f", "ac dec 100 1 10G", loop,
                     self.export(tag, ["tg"], raw=detail)]
        if detail:
            cmds += ["alter CL 100f", "alter @vfb[acmag]=0", "alter @vinput[acmag]=1",
                     "ac dec 100 1 10G", self.export("cerrado", ["v(vout)"], raw=True),
                     "alter @vinput[acmag]=0", "alter @vdd[acmag]=1",
                     "ac dec 100 1 10G", self.export("psrr_cerrado", ["v(vout)"], raw=True)]
        self.run(name, f"VINPUT vinp 0 DC {V_IN} AC 0\nVFB vinn vout DC 0 AC 1",
                 "\n".join(cmds), condition, mos=True, model=model, nodeset=True)
        result = dict(op=self.op(self.data(f"{name}_op")[0,1:]), cargas={})
        result["op"]["potencia_w"] = result["op"]["ivdd_a"]*condition[1]
        for cl in loads:
            tag = f"{name}_{cl}f"
            f, (z,) = self.read_ac(tag, ["T"])
            metrics, mag, phase = ac_metrics(f, z, loop=True)
            table(self.work/f"{tag}.csv", ["f_Hz","magnitud_dB","fase_deg"], [f,mag,phase])
            result["cargas"][str(cl)] = metrics
        if detail:
            f, (z,) = self.read_ac("cerrado", ["A"])
            metrics, mag, phase = ac_metrics(f,z)
            result["lazo_cerrado"] = metrics
            table(self.work/"cerrado.csv", ["f_Hz","magnitud_dB","fase_deg"], [f,mag,phase])
            _, (z,) = self.read_ac("psrr_cerrado", ["A_vdd"])
            result["psrr_cerrado_salida_db_1hz"] = float(-20*np.log10(abs(z[0])))
        return result

    def open(self, name, op, condition=("tt", 1.8, 27), *, detail=False):
        cm = (op["vinp_v"] + op["vinn_v"])/2
        vd = op["error_vinp_menos_vinn_v"]
        excitation = (f"VCM cm 0 DC {cm:.13g} AC 0\nVDIFF diff 0 DC {vd:.13g} AC 1\n"
                      "EP vinp cm diff 0 0.5\nEN vinn cm diff 0 -0.5\nITEST 0 vout DC 0 AC 0")
        cmds = ["op", self.export(f"{name}_op", NODE, raw=detail), "ac dec 100 1 10G",
                self.export(name, ["v(vout)","v(xdut.n1)"], raw=detail)]
        extra = ""
        if detail:
            dcc = (f"dc VDIFF {vd:.13g} {vd+0.002:.13g} 2u", f"dc VDIFF {vd:.13g} {vd-0.002:.13g} -2u")
            cap = next(row for row in parse(self.model.read_text())[1] if "cap_mim" in " ".join(row))
            cap[0:3] = ["XMEAS", "ctest", "0"]
            extra = "VCAP ctest 0 AC 1\n"+" ".join(cap)
            cmds += ["save i(vcap)", "alter @vdiff[acmag]=0", "alter @vcm[acmag]=1",
                     "ac dec 100 1 10G", self.export("modo_comun", ["v(vout)"], raw=True),
                     "alter @vcm[acmag]=0", "alter @vdd[acmag]=1", "ac dec 100 1 10G",
                     self.export("psrr_abierto", ["v(vout)"], raw=True),
                     "alter @vdd[acmag]=0", "alter @itest[acmag]=1",
                     "ac dec 100 1 10G", self.export("rout", ["v(vout)","i(vcap)"], raw=True),
                     dcc[0], self.export("diferencial_pos", NODE, raw=True),
                     dcc[1], self.export("diferencial_neg", NODE, raw=True),
                     "alter VDIFF 0", "op", self.export("diferencial_cero",NODE)]
        self.run(name, excitation, "\n".join(cmds), condition, nodeset=True, extra=extra)
        op_table = self.data(f"{name}_op")[0,1:]
        assert abs(op_table[2]-op["vout_v"]) < 2e-4, (op_table[2], op["vout_v"])
        f, (out, n1) = self.read_ac(name, ["A","A1"])
        metrics, mag, phase = ac_metrics(f, out)
        metrics.update(a1_vv=float(n1[0].real), a2_vv=float((out[0]/n1[0]).real),
                       vout_op_v=float(op_table[2]))
        table(self.work/f"{name}.csv", ["f_Hz","magnitud_dB","fase_deg","A1_abs","A2_abs"],
              [f,mag,phase,abs(n1),abs(out/n1)])
        if detail:
            _, (cmout,) = self.read_ac("modo_comun", ["A_cm"])
            _, (vddout,) = self.read_ac("psrr_abierto", ["A_vdd"])
            _, (rout, icap) = self.read_ac("rout", ["Z", "Icap"])
            cm_low = float(abs(cmout[0]))
            metrics.update(cmrr_db_1hz=float(20*np.log10(abs(out[0])/max(cm_low, 1e-15))),
                           acm_vv_1hz=cm_low,
                           psrr_db_1hz=float(20*np.log10(abs(out[0])/abs(vddout[0]))),
                           avdd_vv_1hz=float(abs(vddout[0])),
                           rout_ohm_1hz=float(abs(rout[0])),
                           mim_f_1hz=float(-icap[0].imag/(2*np.pi*f[0])),
                           vout_entradas_iguales_v=float(self.data("diferencial_cero")[0,3]))
            table(self.work/"rechazo.csv", ["f_Hz","CMRR_dB","PSRR_dB","Rout_ohm"],
                  [f,20*np.log10(abs(out)/np.maximum(abs(cmout),1e-15)),
                   20*np.log10(abs(out)/np.maximum(abs(vddout),1e-15)),abs(rout)])
            dc = np.vstack((self.data("diferencial_neg")[:0:-1], self.data("diferencial_pos")))
            table(self.work/"diferencial.csv", ["Vdiff_V","VinP_V","VinN_V","Vout_V",
                                               "N1_V","NX_V","Tail_V","Vref_V","I_VDD_A"], dc.T)
        return metrics

    def dc_ranges(self):
        servo = ("VCM cm 0 1.03\nVTARGET target 0 1.03\n"
                 "BERR diff 0 V=min(0.2,max(-0.2,500*(v(target)-v(vout))))\n"
                 "EP vinp cm diff 0 0.5\nEN vinn cm diff 0 -0.5")
        vectors = NODE + self.bsim
        limits = {}
        for name, source, low, high in (("icmr","VCM",.2,1.65),("excursion","VTARGET",.04,1.76),
                                         ("seguidor","VINPUT",.2,1.65)):
            stimulus = servo if name != "seguidor" else "VINPUT vinp 0 1.03\nVFB vinn vout 0"
            self.run(name, stimulus,
                     f"dc {source} 1.03 {low} -0.005\n"+self.export(name+"_neg", vectors, raw=True)+
                     f"\ndc {source} 1.03 {high} 0.005\n"+self.export(name+"_pos", vectors, raw=True),
                     mos=True, nodeset=True)
            if name=="icmr":
                center=self.op(self.data(name+"_pos")[0,1:])
                limits["offset_sistematico_v"]=center["error_vinp_menos_vinn_v"]
                limits["offset_vout_v"]=center["vout_v"]
            dc = np.vstack((self.data(name+"_neg")[:0:-1], self.data(name+"_pos")))
            params = dc[:,9:].reshape(len(dc),len(self.mos),len(FIELDS))
            margins = abs(params[:,:,FIELDS.index("vds")])-abs(params[:,:,FIELDS.index("vdsat")])
            minimum = np.min(margins, axis=1)
            target = 1.03 if name == "icmr" else dc[:,0]
            tracking = abs(dc[:,3]-target)<=0.005
            index = dc[:,0] if name == "icmr" else dc[:,3] if name == "excursion" else dc[:,0]
            limits[name] = dict(saturacion_y_error_5mv_v=window_range(index, tracking&(minimum>0),1.03),
                                error_5mv_v=window_range(index,tracking,1.03))
            table(self.work/f"{name}.csv", ["Control_V","VinP_V","VinN_V","Vout_V","N1_V","NX_V","Tail_V",
                                            "Vref_V","I_VDD_A","margen_min_V",*self.mos],
                  [*dc[:,:9].T,minimum,*margins.T])
        return limits

    def transients(self):
        results = {}
        cases = [
            ("escalon_pequeno", "PULSE(1.02 1.04 0.5u 0.2n 0.2n 1u 2u)", ".25n 2.45u 0 .25n"),
            ("escalon_grande", "PULSE(.89 1.29 0.5u 0.2n 0.2n 1u 2u)", ".25n 2.45u 0 .25n"),
            ("recuperacion", "PWL(0 1.03 .5u 1.03 .5002u 1.7 1.3u 1.7 1.3002u 1.03 2.2u 1.03 "
             "2.2002u .45 3u .45 3.0002u 1.03 4u 1.03)", ".5n 4u 0 .5n"),
            ("seno", "SIN(1.03 10m 1Meg)", "1n 14u 0 1n"),
        ]
        vectors = ["v(vinp)","v(vout)","v(xdut.n1)","i(vdd)"]
        for tag, stim, tran in cases:
            self.run(tag, f"VINPUT vinp 0 {stim}\nVFB vinn vout 0",
                     f"tran {tran}\n"+self.export(tag,vectors,raw=True),nodeset=True)
            data = self.data(tag)
            t, vi, vo = data[:,:3].T
            table(self.work/f"{tag}.csv", ["t_s","Vin_V","Vout_V","N1_V","I_VDD_A"],data.T)
            if tag.startswith("escalon"):
                edges = []
                for edge, direction in ((.5e-6,1),(1.5004e-6,-1)):
                    t0 = (t >= edge-.1e-6) & (t < edge)
                    tr = (t >= edge) & (t <= edge+.8e-6)
                    local, response = t[tr], vo[tr]
                    before, after = np.mean(vo[t0]), np.mean(response[local>edge+.7e-6])
                    step = after-before
                    norm = (response-before)/step
                    over = max(0, (max(norm)-1)*100)
                    outside = np.where(abs(norm-1)>.01)[0]
                    settle = None if len(outside) and outside[-1]==len(norm)-1 else (
                        0 if not len(outside) else float(local[outside[-1]+1]-edge))
                    t20 = crossing_linear(local,norm,.2,True)
                    t80 = crossing_linear(local,norm,.8,True)
                    delay = 1e-9
                    mids = local[(local>=t20) & (local<=t80)]
                    slopes = direction*(np.interp(mids+delay,local,response)
                                        -np.interp(mids-delay,local,response))/(2*delay)
                    slew = direction*.6*abs(step)/(t80-t20)
                    edges.append(dict(sentido=direction,paso_v=float(step),sobreimpulso_pct=float(over),
                                      asentamiento_s=settle,pendiente_20_80_v_s=float(slew),
                                      pendiente_pico_2ns_v_s=float(direction*np.max(slopes)),
                                      pendiente_p20_p80_v_s=[float(v) for v in np.percentile(slopes,[20,80])]))
                results[tag] = edges
            elif tag=="seno":
                grid = 8e-6+np.arange(6000)*1e-9
                z = np.fft.rfft(np.interp(grid,t,vo))
                x = np.fft.rfft(np.interp(grid,t,vi))
                harmonic = abs(z[np.arange(1,11)*6])
                results[tag] = dict(ganancia_vv=float(harmonic[0]/abs(x[6])),
                                    fase_deg=float(np.angle(z[6]/x[6],deg=True)),
                                    thd_pct=float(100*np.linalg.norm(harmonic[1:])/harmonic[0]))
            else:
                nominal = float(np.mean(vo[t<.4e-6]))
                delays = []
                for edge, until in ((1.3002e-6,2.2e-6),(3.0002e-6,4e-6)):
                    outside = np.flatnonzero((t>=edge) & (t<until) & (abs(vo-nominal)>.002))
                    delays.append(float(t[outside[-1]+1]-edge) if len(outside) and
                                  outside[-1]+1<len(t) and t[outside[-1]+1]<until else None)
                results[tag] = dict(min_v=float(min(vo)),max_v=float(max(vo)),recuperacion_2mv_s=delays)
        return results

    def compensation(self):
        table_rows = []
        for cap, resistance in ((250,0),(500,0),(1000,0),(1500,0),(500,3000)):
            name = f"comp_{cap}f_{resistance}r"
            alternate = self.work/f"{name}_dut.spice"
            model = self.model.read_text()
            replacement = (f"CC n1 c_int {cap}f\nRZ c_int vout {resistance}" if resistance
                           else f"CC n1 vout {cap}f")
            alternate.write_text(re.sub(r"^XCC .*", replacement, model, flags=re.M|re.I))
            result = self.loop(name, model=alternate)
            for cl, item in result["cargas"].items():
                table_rows.append((cap,resistance,int(cl),item["ugb_hz"],item["margen_fase_deg"],
                                   item["margen_ganancia_db"],len(item["cruces_0db"])))
        with (self.work/"compensacion.csv").open("w") as file:
            writer = csv.writer(file)
            writer.writerow(["Cc_fF","Rz_ohm","Cl_fF","UGB_Hz","PM_deg","GM_dB","cruces_0dB"])
            writer.writerows(table_rows)

    def run_all(self, extra=True):
        feedback = self.loop("lazo", detail=True)
        op = feedback["op"]
        summary = dict(lazo=feedback, abierto=self.open("ganancia",op,detail=True))
        with ThreadPoolExecutor(max_workers=2) as pool:
            tests = pool.submit(self.dc_ranges), pool.submit(self.transients)
            summary.update(dc=tests[0].result(), transitorio=tests[1].result())
        json_save(self.work/"resumen.json", summary)
        if extra:
            def corner(condition):
                p, v, t = condition
                name = f"pvt_{p}_{v}_{t}"
                result = self.loop(name,condition,loads=(100,))
                result["abierto"] = self.open(name+"_ganancia",result["op"],condition)
                return name, result

            with ThreadPoolExecutor(max_workers=2) as pool:
                json_save(self.work/"pvt.json",dict(pool.map(corner,PVT)))
            if self.mode=="pre":
                self.compensation()
        print(f"CARACTERIZADO {self.mode}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("mode", choices=("pre","post"))
    parser.add_argument("--nominal", action="store_true")
    args = parser.parse_args()
    Characterization(Path.cwd(),args.mode).run_all(extra=not args.nominal)
