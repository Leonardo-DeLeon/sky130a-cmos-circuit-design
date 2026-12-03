"""Exporta gráficas pre y post a partir de los CSV de la corrida."""
import csv
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt


def series(mode, name, key):
    with Path(mode,name+".csv").open() as f:
        return [float(row[key]) for row in csv.DictReader(f)]


def curve(ax, name, x, y, *, mx=1., my=1., color="C0", label=None, mode="pre", **style):
    x = [v*mx for v in series(mode,name,x)]
    y = [v*my for v in series(mode,name,y)]
    ax.plot(x,y, "-" if mode=="pre" else "--", color=color, label=label, **style)


def axis(ax, xlabel, ylabel):
    ax.set(xlabel=xlabel, ylabel=ylabel)
    ax.grid(alpha=.28)
    ax.legend(loc="best", fontsize=8)


def save(fig, name):
    fig.savefig(name+".svg", bbox_inches="tight")
    plt.close(fig)


fig, (full,zoom) = plt.subplots(1,2,figsize=(11,4), layout="constrained")
for mode in ("pre","post"):
    for n,bias in enumerate((394,444,494)):
        curve(full,f"dc_{bias}mV","VOUT_V","IOUT_A",my=1e6,color=f"C{n}",
              mode=mode,label=f"{bias} mV · {mode}")
    curve(zoom,"dc_444mV","VOUT_V","IOUT_A",my=1e6,mode=mode,label=mode)
for ax in (full,zoom):
    axis(ax,"VOUT (V)","IOUT (µA)")
zoom.set(xlim=(0,1.52),title="Detalle a VBIAS = 444 mV")
full.set_title("Generación de corriente PMOS")
save(fig,"corriente_vs_vout")

fig, (ax,log) = plt.subplots(1,2,figsize=(11,4), layout="constrained")
for mode in ("pre","post"):
    curve(ax,"bias","VBIAS_V","IOUT_A",my=1e6,mode=mode,label=mode)
    curve(log,"bias","VBIAS_V","IOUT_A",my=1e6,mode=mode,label=mode)
    log.set_yscale("log")
axis(ax,"VBIAS (V)","IOUT (µA)")
axis(log,"VBIAS (V)","IOUT (µA)")
ax.set_title("Control por VBIAS a VOUT = 0.9 V")
log.set_title("Corriente residual y corte")
save(fig,"corriente_vs_vbias")

fig, (ax,phase) = plt.subplots(2,1,figsize=(8,6),sharex=True,layout="constrained")
for mode in ("pre","post"):
    curve(ax,"zout","f_Hz","Z_desembebida_ohm",mode=mode,label=mode)
    curve(phase,"zout","f_Hz","fase_deg",mode=mode,label=mode)
ax.set(xscale="log",yscale="log",title="Impedancia de salida con carga de 10 fF")
axis(ax,"","|ZOUT| (Ω)")
axis(phase,"Frecuencia (Hz)","Fase (°)")
save(fig,"impedancia_salida")

fig, (ax,v,ci) = plt.subplots(3,1,figsize=(9,8),sharex=True,layout="constrained")
for mode in ("pre","post"):
    curve(ax,"tran","tiempo_s","IOUT_A",mx=1e9,my=1e6,mode=mode,label=mode)
    curve(v,"tran","tiempo_s","VOUT_V",mx=1e9,mode=mode,label=mode)
    curve(ci,"tran","tiempo_s","ICLOAD_A",mx=1e9,my=1e6,mode=mode,label=f"Cload · {mode}")
    curve(ci,"tran","tiempo_s","ID_BSIM_A",mx=1e9,my=1e6,mode=mode,color="C1",label=f"ID BSIM · {mode}")
for t in (20,40,60,80,100,120):
    for panel in (ax,v,ci):
        panel.axvline(t,color=".65",linewidth=.7)
ax.set_title("Programación, cambios de carga y recuperación")
axis(ax,"","IOUT (µA)")
axis(v,"","VOUT (V)")
axis(ci,"Tiempo (ns)","Corriente (µA)")
save(fig,"transitorio_carga")
