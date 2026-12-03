"""Figuras de las formas de onda y caracterizaciones eléctricas."""
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import medir

MODES = ("pre","post")
TITLE = {"pre":"Pre-layout", "post":"Post-layout RC"}
COLORS = {"pre":"#1569a6","post":"#a84218"}
plt.rcParams.update({"font.size":10,"axes.grid":True,"grid.alpha":.19,"axes.spines.right":False,
                     "axes.spines.top":False,"svg.hashsalt":"RING5","figure.facecolor":"white"})

def save(fig,name):
    fig.savefig(f"{name}.svg",metadata={"Date":None})
    plt.close(fig)


def data(mode,case):
    return medir.raw(Path(mode)/case/"ondas.raw")


def summary(mode,case):
    return json.loads((Path(mode)/case/"medidas.json").read_text())


def numeric(mode, case):
    return summary(mode,case).get("frecuencia_MHz")


def plot_start():
    fig,axs = plt.subplots(4,2,figsize=(11,9),sharex=True,sharey=True,layout="constrained")
    cases = ("A_constante","B_rampa","C_pos","C_neg")
    names = ("A · Constante", "B · Rampa", "C · Pulso positivo", "C · Pulso negativo")
    for row,(case,name) in enumerate(zip(cases,names)):
        for col,mode in enumerate(MODES):
            ax=axs[row,col]
            raw=data(mode,case)
            t=raw["time"]*1e9
            keep=t<=6
            for key,label,color in (("v(vdd)","VDD","#717171"),("v(xosc.n5)","N5","#266995"),("v(out)","OUT","#a84218")):
                ax.plot(t[keep],raw[key][keep],color=color,label=label,lw=1.05)
            stat=summary(mode,case)
            stable=stat.get("estable_desde_ns")
            if stable is not None and stable<=6:
                ax.axvline(stable,color="#327f4b",lw=1,ls="--",label="Inicio estable")
            ax.set_title(f"{name} · {TITLE[mode]}",loc="left")
            ax.set_ylabel("Tensión (V)")
            ax.set_ylim(-.22,2.09)
    axs[0,0].legend(loc="lower right",ncol=3,fontsize=8)
    for ax in axs[-1,:]:
        ax.set_xlabel("Tiempo desde inicio (ns)")
    save(fig,"arranque_pre_post")


def aligned(mode):
    raw=data(mode,"C_pos")
    t=raw["time"]
    start=medir.crossings(t,raw["v(xosc.n5)"],.9)
    a=start[start>=43e-9][0]
    return raw,(t-a)*1e9


def plot_steady():
    fig,axs=plt.subplots(6,2,figsize=(11,8),sharex=True,sharey=True,layout="constrained")
    keys=[(f"N{i}",f"v(xosc.n{i})") for i in range(1,6)]+[("OUT","v(out)")]
    for col,mode in enumerate(MODES):
        raw,t=aligned(mode)
        keep=(t>=-.03)&(t<=1.5)
        for row,(name,key) in enumerate(keys):
            ax=axs[row,col]
            ax.plot(t[keep],raw[key][keep],color=COLORS[mode],lw=1.3)
            ax.axhline(.9,color="#7c7c7c",lw=.7,ls=":")
            ax.set_ylabel(f"{name} (V)")
            ax.set_ylim(-.25,2.1)
        axs[0,col].set_title(TITLE[mode],loc="left")
        axs[-1,col].set_xlabel("Tiempo respecto al cruce ascendente de N5 (ns)")
    save(fig,"etapas_estacionarias")


def plot_overlay():
    fig,axs=plt.subplots(3,1,figsize=(9.8,6.6),sharex=True,layout="constrained")
    for mode in MODES:
        raw,t=aligned(mode)
        keep=(t>=-.06)&(t<=1.5)
        axs[0].plot(t[keep],raw["v(xosc.n5)"][keep],label=TITLE[mode],color=COLORS[mode])
        axs[1].plot(t[keep],raw["v(out)"][keep],label=TITLE[mode],color=COLORS[mode])
        axs[2].plot(t[keep],-1e6*raw["i(vvdd)"][keep],label=TITLE[mode],color=COLORS[mode])
    for ax,label in zip(axs,("N5 (V)","OUT (V)","IDD (µA)")):
        ax.set_ylabel(label)
    axs[0].legend()
    axs[-1].set_xlabel("Tiempo respecto al cruce ascendente de N5 (ns)")
    save(fig,"comparacion_estacionaria")


def plot_inv():
    fig,axs=plt.subplots(1,2,figsize=(10,3.6),layout="constrained")
    dc=data("pre","INV_DC")
    axs[0].plot(dc["v(vin)"],dc["v(vdrv)"],color=COLORS["pre"],label="VTC")
    axs[0].plot([0,1.8],[0,1.8],color="#777777",ls=":",label="Vout = Vin")
    axs[0].set(xlabel="Vin (V)",ylabel="Vout (V)",title="Punto de equilibrio DC")
    axs[0].legend()
    x=data("pre","INV_FO1_slew_anillo")
    t=x["time"]*1e9
    take=(t>6.3)&(t<7.7)
    for key,label in (("v(vin)","Entrada"),("v(vdrv)","Salida DUT / entrada receptora"),
                      ("v(vrx)","Salida receptora")):
        axs[1].plot(t[take],x[key][take],label=label)
    axs[1].set(xlabel="Tiempo (ns)",ylabel="Tensión (V)",title="Inversor FO1 con entrada representativa")
    axs[1].legend(fontsize=8)
    save(fig,"inversor_fo1")


def plot_load():
    if not Path("post/carga_1f").exists():
        return
    fig,axs=plt.subplots(1,2,figsize=(10,3.9),layout="constrained")
    cases=["carga_1f","C_pos","carga_50f","carga_100f"]
    for mode in MODES:
        vals=[summary(mode,c) for c in cases]
        caps=[x["cap"] for x in vals]
        axs[0].semilogx(caps,[x.get("frecuencia_MHz") for x in vals],"o-",label=TITLE[mode],color=COLORS[mode])
        axs[1].semilogx(caps,[x.get("señales",{}).get("OUT",{}).get("Vmax_V") for x in vals],"o-",label=TITLE[mode],color=COLORS[mode])
    for ax,label in zip(axs,("Frecuencia interna (MHz)","Máximo OUT (V)")):
        ax.set(xlabel="Carga externa en OUT (fF)",ylabel=label,xticks=[1,10,50,100],
               xticklabels=["1","10","50","100"])
        ax.legend()
    axs[1].axhline(1.62,color="#777777",ls=":",label="90 % de VDD")
    save(fig,"efecto_carga")


if __name__ == "__main__":
    plot_start()
    plot_steady()
    plot_overlay()
    plot_inv()
    plot_load()
