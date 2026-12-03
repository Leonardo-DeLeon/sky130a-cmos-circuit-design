"""Exporta las gráficas analógicas en SVG a partir de las tablas y ondas guardadas."""
import csv
import json
import os
from pathlib import Path
import sys
import tempfile


def series(path):
    with path.open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def col(rows, key, factor=1):
    return [float(row[key]) * factor for row in rows]


def save(fig, dest, title):
    fig.align_ylabels()
    fig.savefig(dest, metadata={"Title": title, "Date": None}, bbox_inches="tight")
    plt.close(fig)


def traces(ax, rows, x, y, scale=1):
    for model, table in rows.items():
        ax.plot(col(table, x), col(table, y, scale), label=LABELS[model], **STYLES[model])


def dc(run, results):
    rows = {model: series(run / model / "dc.csv") for model in LABELS}
    fig, axes = plt.subplots(1, 2, figsize=(10, 4.1), layout="constrained")
    fig.suptitle("Curva de transferencia del inversor · SKY130A TT")
    for ax in axes:
        traces(ax, rows, "vin_V", "vout_V")
        ax.plot([0, 1.8], [0, 1.8], color="#64748b", ls=":", label="Vout = Vin", zorder=0)
        ax.set(xlabel="Vin (V)", ylabel="Vout (V)")
    axes[0].set(xlim=(0, 1.8), ylim=(0, 1.8), title="Barrido completo")
    axes[0].legend(loc="upper right")
    axes[1].set(xlim=(0.79, 0.862), ylim=(0.3, 1.6), title="Región de transición")
    axes[1].axvline(results["pre"]["vin_Q_V"], color="#778396", lw=1, ls=":", label="Polarización común")
    for model, result in results.items():
        crossing = result["vin_igual_vout_V"]
        axes[1].scatter([crossing], [crossing], s=18, color=STYLES[model]["color"], zorder=3)
    axes[1].legend(loc="upper right")
    save(fig, run / "curva_transferencia.svg", "Curva de transferencia")

    fig, ax = plt.subplots(figsize=(7.3, 4.2), layout="constrained")
    traces(ax, rows, "vin_V", "av_diferencial_V_V")
    for model, result in results.items():
        ax.axvspan(result["region_util_min_V"], result["region_util_max_V"],
                   color=STYLES[model]["color"], alpha=.10)
        ax.scatter(result["vin_max_ganancia_V"], result["ganancia_max_V_V"],
                   color=STYLES[model]["color"], zorder=3, s=24)
    ax.set(title="Ganancia diferencial DC · Región de transición", xlim=(0.70, 0.93),
           xlabel="Vin (V)", ylabel="dVout/dVin (V/V)")
    ax.legend(loc="upper left")
    save(fig, run / "ganancia_diferencial.svg", "Ganancia diferencial")

    fig, ax = plt.subplots(figsize=(7.3, 3.8), layout="constrained")
    traces(ax, rows, "vin_V", "idd_A", 1e6)
    ax.axvline(results["pre"]["vin_Q_V"], color="#778396", lw=1, ls=":", label="Polarización común")
    ax.set(title="Corriente estática del inversor", xlabel="Vin (V)", ylabel="IDD (µA)", xlim=(0, 1.8))
    ax.legend()
    save(fig, run / "corriente_dc.svg", "Corriente de alimentación")


def bode(run):
    colors = {10: "#1565a3", 50: "#a64b18", 100: "#34785a"}
    for key, ylabel, file in (("magnitud_dB", "Magnitud (dB)", "bode_magnitud"),
                              ("fase_deg", "Fase (°)", "bode_fase")):
        fig, ax = plt.subplots(figsize=(8.3, 4.4), layout="constrained")
        for load, color in colors.items():
            for model in LABELS:
                rows = series(run / model / f"ac_{load}f.csv")
                ax.semilogx(col(rows, "f_Hz"), col(rows, key), color=color, ls=STYLES[model]["ls"],
                            label=f"{load} fF · {LABELS[model]}")
                if key == "magnitud_dB":
                    item = next(row for row in series(run / model / "ac_medidas.csv") if int(row["carga_fF"]) == load)
                    ax.scatter(float(item["f3dB_Hz"]), float(item["av_bf_dB"]) - 3, color=color,
                               marker="o" if model == "pre" else "x", s=25, zorder=3)
        ax.set(xlim=(1e3, 1e11), xlabel="Frecuencia (Hz)", ylabel=ylabel, title=f"Bode · {ylabel.split(' (')[0]}")
        ax.legend(ncols=2, loc="lower left")
        save(fig, run / (file + ".svg"), ylabel)


def transient(run):
    cols = (1, 10, 20, 50)
    fig, axes = plt.subplots(2, len(cols), figsize=(12, 5.1), sharex=True, layout="constrained")
    fig.suptitle("Respuesta sinusoidal a 1 MHz · Carga de 10 fF")
    for amp, (vin_axis, vout_axis) in zip(cols, axes.T):
        for model in LABELS:
            path = run / model / f"tran_{amp}mV.tsv"
            with path.open(encoding="utf-8") as handle:
                next(handle)
                samples = [tuple(map(float, line.split())) for line in handle]
            time, vin, vout = zip(*(row for row in samples if 4e-6 <= row[0] <= 6e-6 + 1e-13))
            time_us = [(value - 4e-6) * 1e6 for value in time]
            if model == "pre":
                vin_axis.plot(time_us, vin, color="#46536a")
            vout_axis.plot(time_us, vout, label=LABELS[model], **STYLES[model])
        vin_axis.set_title(f"{amp} mV pico")
        vout_axis.set(xlabel="Tiempo (µs)", xlim=(0, 2), xticks=[0, 0.5, 1, 1.5, 2])
    axes[0, 0].set_ylabel("Vin (V)")
    axes[1, 0].set_ylabel("Vout (V)")
    from matplotlib.ticker import ScalarFormatter
    for ax in axes.flat:
        ax.yaxis.set_major_formatter(ScalarFormatter(useOffset=False))
    axes[-1, -1].legend(loc="lower left")
    save(fig, run / "transitorios.svg", "Transitorios pre y post-layout")

    rows = {model: series(run / model / "transitorio_medidas.csv") for model in LABELS}
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9, 4.1), layout="constrained")
    fig.suptitle("Linealidad · Excitación de 1 MHz")
    traces(ax1, rows, "amplitud_mV", "thd_2_a_10_pct")
    traces(ax2, rows, "amplitud_mV", "error_ganancia_pct")
    ax1.axhline(1, color="#637187", ls=":", label="Límite de 1 %")
    ax2.axhline(-2, color="#637187", ls=":", label="Límite de −2 %")
    ax1.set(xlabel="Amplitud pico (mV)", ylabel="THD, armónicos 2–10 (%)", yscale="log")
    ax2.set(xlabel="Amplitud pico (mV)", ylabel="Cambio respecto a AC (%)")
    for ax in (ax1, ax2):
        ax.legend(loc="lower right")
    save(fig, run / "distorsion.svg", "Distorsión y compresión")


LABELS = {"pre": "Pre-layout", "post": "Post-layout RC"}
STYLES = {"pre": {"color": "#1565a3", "ls": "-"}, "post": {"color": "#ba5529", "ls": "--"}}

if __name__ == "__main__":
    run = Path(sys.argv[1]).resolve()
    with tempfile.TemporaryDirectory(prefix="mpl_", dir=run) as config:
        os.environ["MPLCONFIGDIR"] = config
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
        print(f"Python {sys.version} · Matplotlib {matplotlib.__version__}")
        plt.rcParams.update({"font.size": 10, "axes.spines.right": False, "axes.spines.top": False,
                             "axes.grid": True, "grid.alpha": .25, "svg.fonttype": "none", "svg.hashsalt": "INV_AMP"})
        results = {model: json.loads((run / model / "resumen.json").read_text(encoding="utf-8")) for model in LABELS}
        dc(run, results)
        bode(run)
        transient(run)
