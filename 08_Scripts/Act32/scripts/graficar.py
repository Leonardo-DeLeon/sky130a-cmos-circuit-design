"""Curvas pre/post exportables a SVG."""
import csv
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np


def plot(ax, case, x, ys, *, mode, mx=1, my=1, label=None):
    source = Path(mode)/f"{case}.csv"
    table = np.genfromtxt(source, delimiter=",", names=True, encoding="utf-8")
    for i, y in enumerate(ys.split()):
        ax.plot(table[x]*mx, table[y]*my,
                "-" if mode=="pre" else "--", color=f"C{i}",
                label=(label or y)+" · "+mode)


def panel(ax, xlabel, ylabel):
    ax.set(xlabel=xlabel, ylabel=ylabel)
    ax.grid(alpha=.25)
    ax.legend(loc="best",fontsize=8)


def finish(name):
    plt.savefig(name+".svg",bbox_inches="tight")
    plt.close()


for case, name in (("ganancia","bode_abierto"),("lazo_100f","bode_lazo"),("cerrado","bode_cerrado")):
    fig,(mag,phase)=plt.subplots(2,1,sharex=True,figsize=(7.5,6),layout="constrained")
    for mode in ("pre","post"):
        plot(mag,case,"f_Hz","magnitud_dB",mode=mode,label="Magnitud")
        plot(phase,case,"f_Hz","fase_deg",mode=mode,label="Fase continua")
    mag.axhline(0,color=".5",linewidth=.7)
    phase.set_xscale("log")
    panel(mag,"","Magnitud (dB)")
    panel(phase,"Frecuencia (Hz)","Fase (°)")
    finish(name)

fig,axes=plt.subplots(2,2,figsize=(10,7),layout="constrained")
for ax,case,x,scale,xlabel in zip(axes.flat,("diferencial","icmr","excursion","seguidor"),
                                  ("Vdiff_V","Control_V","Control_V","Control_V"),(1e3,1,1,1),
                                  ("Entrada diferencial (mV)","Modo común (V)","Salida objetivo (V)","Entrada (V)")):
    for mode in ("pre","post"):
        plot(ax,case,x,"Vout_V",mode=mode,mx=scale)
    ax.set_title(case.capitalize())
    panel(ax,xlabel,"VOUT (V)")
finish("curvas_dc")

for name,title in (("escalon_pequeno","Escalón de 20 mV"),("escalon_grande","Escalón de 400 mV"),
                   ("recuperacion","Recuperación tras sobreexcitación"),("seno","Seguimiento senoidal a 1 MHz")):
    fig,ax=plt.subplots(figsize=(8,4),layout="constrained")
    for mode in ("pre","post"):
        plot(ax,name,"t_s","Vin_V Vout_V",mode=mode,mx=1e6)
    if name=="seno":
        ax.set_xlim(8,11)
    ax.set_title(title)
    panel(ax,"Tiempo (µs)","Voltaje (V)")
    finish(name+"_comparado")

fig,(ax,z)=plt.subplots(2,1,sharex=True,figsize=(7.5,6),layout="constrained")
for mode in ("pre","post"):
    plot(ax,"rechazo","f_Hz","CMRR_dB PSRR_dB",mode=mode)
    plot(z,"rechazo","f_Hz","Rout_ohm",mode=mode)
z.set(xscale="log",yscale="log")
panel(ax,"","Rechazo referido a entrada (dB)")
panel(z,"Frecuencia (Hz)","Impedancia de salida (Ω)")
finish("rechazos_rout")

if Path("pre/compensacion.csv").is_file():
    with Path("pre/compensacion.csv").open() as file:
        rows=list(csv.DictReader(file))
    fig,ax=plt.subplots(figsize=(8,4),layout="constrained")
    for cl in ("10","100","1000"):
        selected=[r for r in rows if r["Cl_fF"]==cl and r["Rz_ohm"]=="0"]
        ax.plot([float(r["Cc_fF"]) for r in selected],[float(r["PM_deg"]) for r in selected],marker="o",label=cl+" fF")
    ax.axhline(60,color=".5",linewidth=.7)
    panel(ax,"Cc ideal (fF)","Margen de fase (°)")
    finish("compensacion")
