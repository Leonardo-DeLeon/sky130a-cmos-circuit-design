"""Grafica datos guardados de ambas variantes con Matplotlib."""
import csv
import json
import os
from pathlib import Path
import sys
import tempfile

MODELS = {"pre": "Pre-layout", "post": "Post-layout RC"}
STYLE = {"pre": {"color": "#175f96", "ls": "-"}, "post": {"color": "#b2552b", "ls": "--"}}
TITLES = {"CS_AMP": "NMOS con resistencia externa", "CS_TRIODE_LOAD": "Fuente común con carga PMOS"}


def read(file):
    with file.open(encoding="utf-8", newline="") as text:
        return list(csv.DictReader(text))


def col(data, field, scale=1):
    return [float(item[field])*scale for item in data]


def save(fig, dest, title):
    fig.align_ylabels()
    fig.savefig(dest, metadata={"Title": title, "Date": None}, bbox_inches="tight")
    plt.close(fig)


def traces(ax, tables, x, y, scale=1):
    for mode, rows in tables.items():
        ax.plot(col(rows,x), col(rows,y,scale), label=MODELS[mode], **STYLE[mode])


def dc(folder, results):
    tables = {mode: read(folder/mode/"dc.csv") for mode in MODELS}
    lo = min(x["region_util_min_V"] for x in results.values())
    hi = max(x["region_util_max_V"] for x in results.values())
    fig, axes = plt.subplots(1, 2, figsize=(10,4.2), layout="constrained")
    fig.suptitle(f"{TITLES[folder.name]} · Curva de transferencia")
    for ax in axes:
        traces(ax, tables, "vin_V", "vout_V")
        ax.set(xlabel="Vin (V)", ylabel="Vout (V)")
        ax.legend(loc="upper right")
    axes[0].set(xlim=(0,1.8), ylim=(0,1.8), title="Barrido completo")
    axes[1].set(xlim=(lo-.025,hi+.025), ylim=(0,1.8), title="Región útil de polarización")
    for mode,res in results.items():
        axes[1].axvspan(res["region_util_min_V"],res["region_util_max_V"],color=STYLE[mode]["color"],alpha=.10)
        axes[1].scatter([res["vin_Q_V"]],[res["vout_Q_V"]],color=STYLE[mode]["color"],s=23,zorder=4)
    save(fig, folder/"curva_transferencia.svg", "Curva de transferencia")

    fig, axes = plt.subplots(2, 1, figsize=(7.6,6.2), sharex=True, layout="constrained")
    fig.suptitle(f"{TITLES[folder.name]} · Ganancia diferencial y corriente")
    traces(axes[0], tables, "vin_V","av_diferencial_V_V")
    traces(axes[1], tables, "vin_V","idd_A",1e6)
    for mode,res in results.items():
        axes[0].axvspan(res["region_util_min_V"],res["region_util_max_V"],color=STYLE[mode]["color"],alpha=.10)
        axes[0].scatter([res["vin_Q_V"]],[res["av_dc_V_V"]],color=STYLE[mode]["color"],s=21,zorder=4)
    axes[0].set(ylabel="dVout/dVin (V/V)")
    axes[0].legend()
    axes[1].set(xlim=(lo-.035,hi+.035),ylabel="IDD (µA)",xlabel="Vin (V)")
    save(fig, folder/"ganancia_corriente_dc.svg", "Ganancia diferencial y corriente")


def ac(folder):
    colors = {10: "#19659c", 50: "#a4582d",100: "#317954"}
    for key,ylabel,name in (("magnitud_dB","Magnitud (dB)","bode_magnitud"),
                            ("fase_deg","Fase (°)","bode_fase")):
        fig,ax=plt.subplots(figsize=(8.4,4.4),layout="constrained")
        for load,color in colors.items():
            for mode in MODELS:
                rows=read(folder/mode/f"ac_{load}f.csv")
                ax.semilogx(col(rows,"f_Hz"),col(rows,key),color=color,ls=STYLE[mode]["ls"],
                            label=f"{load} fF · {MODELS[mode]}")
                if key=="magnitud_dB":
                    item=next(row for row in read(folder/mode/"ac_medidas.csv") if int(row["carga_fF"])==load)
                    ax.scatter(float(item["f3dB_Hz"]),float(item["av_bf_dB"])-3,color=color,zorder=3,
                               marker="o" if mode=="pre" else "x",s=27)
        ax.set(xlim=(1e3,1e11),xlabel="Frecuencia (Hz)",ylabel=ylabel,title=f"{TITLES[folder.name]} · Bode")
        ax.legend(ncols=2,loc="lower left")
        save(fig,folder/(name+".svg"),ylabel)


def transient(folder, results):
    amps = tuple(dict.fromkeys((0.1,1, min(r["max_amplitud_lineal_mV"] for r in results.values()),50)))
    fig, axes = plt.subplots(2,len(amps),figsize=(3.0*len(amps),5),sharex=True,layout="constrained")
    fig.suptitle(f"{TITLES[folder.name]} · Seno a 1 MHz y 10 fF")
    for amp,(xax,yax) in zip(amps,axes.T):
        for mode in MODELS:
            with (folder/mode/f"tran_{amp:g}mV.tsv").open(encoding="utf-8") as text:
                next(text)
                samples = [tuple(map(float,line.split())) for line in text]
            t,x,y = zip(*(item for item in samples if 4e-6 <= item[0] <=6e-6+1e-13))
            us=[(time-4e-6)*1e6 for time in t]
            if mode=="pre":
                xax.plot(us,[(v-results[mode]["vin_Q_V"])*1000 for v in x],color="#4c536a")
            yax.plot(us,[(v-results[mode]["vout_Q_V"])*1000 for v in y],label=MODELS[mode],**STYLE[mode])
        xax.set_title(f"{amp:g} mV pico de entrada")
        yax.set(xlabel="Tiempo (µs)",xlim=(0,2))
    axes[0,0].set_ylabel("Variación Vin (mV)")
    axes[1,0].set_ylabel("Variación Vout (mV)")
    axes[1,-1].legend(loc="upper left")
    save(fig,folder/"transitorios.svg","Formas de onda")

    data={mode:read(folder/mode/"transitorio_medidas.csv") for mode in MODELS}
    fig,(ax1,ax2)=plt.subplots(1,2,figsize=(9.3,4.2),layout="constrained")
    fig.suptitle(f"{TITLES[folder.name]} · Distorsión y ganancia fundamental")
    traces(ax1,data,"amplitud_mV","thd_2_a_10_pct")
    traces(ax2,data,"amplitud_mV","error_ganancia_pct")
    ax1.axhline(1,color="#657185",ls=":",label="THD 1 %")
    ax2.axhline(-2,color="#657185",ls=":",label="−2 %")
    ax2.axhline(2,color="#657185",ls=":",label="+2 %")
    ax1.set(xlabel="Entrada pico (mV)",ylabel="THD, armónicos 2–10 (%)",xscale="log",yscale="log")
    ax2.set(xlabel="Entrada pico (mV)",ylabel="Cambio respecto a AC (%)",xscale="log")
    for ax in (ax1,ax2):
        ax.legend()
    save(fig,folder/"distorsion.svg","Distorsión y linealidad")


def sweep_bias(folder):
    rows=read(folder/"pre/barrido_vload.csv")
    fig,ax=plt.subplots(figsize=(7.6,4.3),layout="constrained")
    styles=("#19659c","#a4582d","#317954","#6c5c9c","#757575")
    for row,color in zip(rows,styles):
        bias=float(row["vload_V"])
        name="dc" if bias==0 else f"vp_{bias:.2f}"
        data=read(folder/"pre"/f"{name}.csv")
        ax.plot(col(data,"vin_V"),col(data,"vout_V"),label=f"VLOAD = {bias:.2f} V",color=color,alpha=.60)
        useful=[r for r in data if r["util"]=="True"]
        if useful:
            ax.plot(col(useful,"vin_V"),col(useful,"vout_V"),lw=3,color=color)
    ax.set(xlim=(.55,.79),ylim=(0,1.8),xlabel="Vin (V)",ylabel="Vout (V)",
           title="Barrido de polarización de la carga · Tramos útiles resaltados")
    ax.legend(loc="lower left")
    save(fig,folder/"barrido_vload.svg","Barrido de VLOAD")


if __name__=="__main__":
    run=Path(sys.argv[1]).resolve()
    with tempfile.TemporaryDirectory(prefix="mpl_",dir=run) as config:
        os.environ["MPLCONFIGDIR"]=config
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
        print(f"Python {sys.version} / Matplotlib {matplotlib.__version__}")
        plt.rcParams.update({"font.size":10,"axes.spines.right":False,"axes.spines.top":False,
                             "axes.grid":True,"grid.alpha":.25,"svg.fonttype":"none","svg.hashsalt":"fuente_comun"})
        for top in TITLES:
            folder=run/top
            results={mode:json.loads((folder/mode/"resumen.json").read_text(encoding="utf-8")) for mode in MODELS}
            dc(folder,results)
            ac(folder)
            transient(folder,results)
            if top=="CS_TRIODE_LOAD":
                sweep_bias(folder)
