"""Compara modelos bajo idénticos estímulos y aplica los criterios nominales."""
import csv
import json
from pathlib import Path


def flatten(summary):
    a, lazo, dc, tr = (summary[x] for x in ("abierto","lazo","dc","transitorio"))
    op, loop = lazo["op"], lazo["cargas"]["100"]
    metrics = {
        "VOUT_reposo_V": op["vout_v"],
        "N1_reposo_V": op["n1_v"],
        "NX_reposo_V": op["nx_v"],
        "TAIL_reposo_V": op["tail_v"],
        "IREF_voltaje_V": op["vref_v"],
        "IDD_uA": op["ivdd_a"]*1e6,
        "Consumo_uW": op["potencia_w"]*1e6,
        "Margen_BSIM_min_mV": op["margen_min_v"]*1e3,
        "Offset_mV": dc["offset_sistematico_v"]*1e3,
        "VOUT_con_VDIFF_0_V": a["vout_entradas_iguales_v"],
        "A1_V_V": a["a1_vv"],
        "A2_V_V": a["a2_vv"],
        "Ad_V_V": a["ganancia_vv"],
        "Ad_dB": a["ganancia_db"],
        "BW_abierto_Hz": a["bw_hz"],
        "BW_cerrado_Hz": lazo["lazo_cerrado"]["bw_hz"],
        "UGB_abierto_MHz": a["ugb_hz"]/1e6,
        "UGB_lazo_MHz": loop["ugb_hz"]/1e6,
        "PM_deg": loop["margen_fase_deg"],
        "GM_dB": loop["margen_ganancia_db"],
        "Rout_ohm": a["rout_ohm_1hz"],
        "CMRR_dB": a["cmrr_db_1hz"],
        "PSRR_entrada_dB": a["psrr_db_1hz"],
        "PSRR_cerrado_salida_dB": lazo["psrr_cerrado_salida_db_1hz"],
        "MIM_fF": a["mim_f_1hz"]*1e15,
        "Seno_ganancia_V_V": tr["seno"]["ganancia_vv"],
        "Seno_fase_deg": tr["seno"]["fase_deg"],
        "THD_pct": tr["seno"]["thd_pct"],
        "Recuperacion_ALTA_ns": tr["recuperacion"]["recuperacion_2mv_s"][0]*1e9,
        "Recuperacion_BAJA_ns": tr["recuperacion"]["recuperacion_2mv_s"][1]*1e9,
    }
    for name in ("icmr","excursion","seguidor"):
        bounds = dc[name]["saturacion_y_error_5mv_v"]
        assert bounds is not None, (name, dc[name])
        metrics.update({f"{name}_{tag}_V": val for tag,val in zip(("inferior","superior"), bounds)})
    for name in ("escalon_pequeno","escalon_grande"):
        for edge, tag in zip(tr[name],("subida","bajada")):
            metrics[f"{name}_{tag}_asentamiento_ns"] = edge["asentamiento_s"]*1e9
            metrics[f"{name}_{tag}_sobreimpulso_pct"] = edge["sobreimpulso_pct"]
            metrics[f"{name}_{tag}_pendiente_V_us"] = edge["pendiente_20_80_v_s"]*1e-6
    return metrics


def evaluate(summary):
    op = summary["lazo"]["op"]
    ac = summary["abierto"]
    loop = summary["lazo"]["cargas"]["100"]
    a,b = summary["dc"]["seguidor"]["saturacion_y_error_5mv_v"]
    return {
        "ganancia_40db": ac["ganancia_db"]>=40,
        "solo_un_cruce_descendente_0db": len(loop["cruces_0db"])==1 and loop["cruces_0db"][0]["descendente"],
        "margen_fase_60deg": loop["margen_fase_deg"]>=60,
        "margen_ganancia_6db": loop["margen_ganancia_db"] is None or loop["margen_ganancia_db"]>=6,
        "reposo_todos_en_saturacion": op["margen_min_v"]>0,
        "consumo_150uw": op["potencia_w"]<=150e-6,
        "ventana_seguidor_200mv": b-a>=.2,
        "asentamiento_y_sobreimpulso": all(edge["asentamiento_s"] is not None and
                                         edge["asentamiento_s"]<=1e-6 and edge["sobreimpulso_pct"]<=25
                                         for edge in summary["transitorio"]["escalon_pequeno"]),
        "recuperacion_ambos_extremos": all(t is not None for t in summary["transitorio"]["recuperacion"]["recuperacion_2mv_s"]),
    }


def mos_table(mode, summary):
    with (Path(mode)/"mos_reposo.csv").open("w") as file:
        writer = csv.writer(file)
        writer.writerow(["Dispositivo","Id_uA","gm_uS","gmb_uS","gds_uS","Vth_V","Vdsat_V","Vgs_V","Vds_V","Margen_V","Region"])
        for name, m in sorted(summary["lazo"]["op"]["mos"].items()):
            writer.writerow([name[1:].upper(),*[m[k]*1e6 for k in ("id","gm","gmbs","gds")],
                             *[m[k] for k in ("vth","vdsat","vgs","vds","margen_v")],
                             "saturación BSIM" if m["margen_v"]>0 else "fuera de saturación BSIM"])


def main():
    modes = ("pre","post")
    summaries = {m:json.loads((Path(m)/"resumen.json").read_text()) for m in modes}
    data = {m:flatten(s) for m,s in summaries.items()}
    checks = {m:evaluate(s) for m,s in summaries.items()}
    for m in modes:
        mos_table(m,summaries[m])
    with Path("comparacion.csv").open("w") as file:
        writer = csv.writer(file)
        writer.writerow(["Metrica","Pre","Post_RC","Post_menos_pre"])
        for key, value in data["pre"].items():
            post = data["post"][key]
            writer.writerow([key,value,post,post-value])
    with Path("pvt_carga.csv").open("w") as file:
        writer = csv.writer(file)
        writer.writerow(["Modelo","Caso","Carga_fF","Ad_dB_100fF","PM_deg","GM_dB","UGB_MHz",
                         "Cruces_0dB","Margen_BSIM_min_mV","IDD_uA","P_uW","VOUT_V"])
        for mode in modes:
            cases = {"tt_1.8_27": {
                **summaries[mode]["lazo"],"abierto":summaries[mode]["abierto"]}}
            other = Path(mode)/"pvt.json"
            if other.is_file():
                cases.update(json.loads(other.read_text()))
            for name, case in cases.items():
                op = case["op"]
                for load, row in case["cargas"].items():
                    writer.writerow([mode,name,load,case["abierto"]["ganancia_db"] if load=="100" else "",
                                     row["margen_fase_deg"],row["margen_ganancia_db"],row["ugb_hz"]/1e6,
                                     len(row["cruces_0db"]),op["margen_min_v"]*1e3,op["ivdd_a"]*1e6,
                                     op["potencia_w"]*1e6,op["vout_v"]])
    Path("validacion_electrica.json").write_text(json.dumps(checks,indent=2)+"\n")
    assert all(all(c.values()) for c in checks.values()), checks
    print("VERIFICACION_ELECTRICA_NOMINAL_OK")


if __name__ == "__main__":
    main()
