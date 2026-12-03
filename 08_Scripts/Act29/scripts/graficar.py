"""Genera gráficas comparativas a partir de las tablas de la corrida."""
import csv
from pathlib import Path
import tempfile


ROOT = Path.cwd()
MODES = {"pre": ("Pre-layout", "-"), "post": ("Post-layout RC", "--")}
COLORS = ("#135d91", "#b44a22", "#307653", "#5b4b82", "#786421")


def table(file):
    with Path(file).open(newline="") as handle:
        return list(csv.DictReader(handle))


def col(rows, key, scale=1):
    return [float(r[key])*scale for r in rows]


def label(ax, x, y, log=False):
    ax.set(xlabel=x, ylabel=y)
    if log:
        ax.set_xscale("log")


def save(fig, name):
    fig.savefig(ROOT / (name + ".svg"), metadata={"Date": None}, bbox_inches="tight")
    plt.close(fig)


def overlay(ax, filename, x, y, scale=1):
    for i, (mode, (name, style)) in enumerate(MODES.items()):
        rows = table(Path(mode)/filename)
        ax.plot(col(rows, x), col(rows, y, scale), label=name, ls=style, color=COLORS[i])


def dc():
    fig, axes = plt.subplots(2, 2, figsize=(10, 7), layout="constrained")
    fig.suptitle("Seguidor de fuente · Barrido de VIN a VBIAS = 0.75 V")
    for ax, y, text, scale in zip(axes.flat,
                                  ("vout_V", "av_diferencial_V_V", "idd_A", "m1_vth"),
                                  ("VOUT (V)", "dVOUT/dVIN (V/V)", "IDD (µA)", "Vth de M1 (V)"),
                                  (1, 1, 1e6, 1)):
        overlay(ax, "dc.csv", "vin_V", y, scale)
        label(ax, "VIN (V)", text)
    axes[0, 0].legend()
    axes[0, 1].axhline(.8, color="#80838a", ls=":")
    save(fig, "barrido_dc")

    fig, axes = plt.subplots(1, 2, figsize=(10, 4), layout="constrained")
    fig.suptitle("Efecto de VBIAS · Tramos útiles post-layout resaltados")
    for i, bias in enumerate((.68, .72, .75, .78, .82)):
        rows = table("post/dc.csv" if bias == .75 else f"post/dc_vbias_{bias:.2f}.csv")
        for ax, field, scale in zip(axes, ("vout_V", "idd_A"), (1, 1e6)):
            name = f"{bias:.2f} V"
            ax.plot(col(rows, "vin_V"), col(rows, field, scale), lw=1, alpha=.75, color=COLORS[i], label=name)
            useful = [r for r in rows if r["util"] == "True"]
            if useful:
                ax.plot(col(useful, "vin_V"), col(useful, field, scale), lw=2.5, color=COLORS[i])
    label(axes[0], "VIN (V)", "VOUT (V)")
    label(axes[1], "VIN (V)", "IDD (µA)")
    axes[0].legend(title="VBIAS")
    save(fig, "barrido_vbias")


def bode():
    for name, field, unit in (("bode_magnitud", "magnitud_dB", "Magnitud (dB)"),
                              ("bode_fase", "fase_deg", "Fase (°)")):
        fig, ax = plt.subplots(figsize=(8.4, 4.5), layout="constrained")
        for i, load in enumerate((10, 50, 100)):
            for mode, (mode_name, style) in MODES.items():
                rows = table(f"{mode}/ac_{load}f.csv")
                ax.plot(col(rows, "f_Hz"), col(rows, field), label=f"{load} fF · {mode_name}",
                        color=COLORS[i], ls=style)
                if field == "magnitud_dB":
                    point = next(r for r in table(f"{mode}/ac_medidas.csv") if int(r["carga_fF"]) == load)
                    ax.scatter(float(point["f3dB_Hz"]), float(point["av_bf_dB"])-3,
                               color=COLORS[i], s=21, marker="o" if mode == "pre" else "x")
        label(ax, "Frecuencia (Hz)", unit, log=True)
        ax.set_title("Seguidor de fuente · Respuesta en frecuencia")
        ax.legend(ncols=2)
        save(fig, name)


def time_data(filename, window):
    with Path(filename).open() as f:
        next(f)
        rows = [tuple(map(float, s.split())) for s in f]
    return zip(*(r for r in rows if window[0] <= r[0] <= window[1]))


def transient():
    fig, axes = plt.subplots(1, 2, figsize=(10, 4.5), layout="constrained")
    for ax, (tag, title) in zip(axes, (("tran_450mV", "Nominal · 450 mV pico"),
                                      ("tran_sobrecarga", "Sobrecarga · 550 mV pico"))):
        for i, (mode, (mode_name, style)) in enumerate(MODES.items()):
            times, vin, vout = time_data(f"{mode}/{tag}.tsv", (4e-6, 6e-6+1e-13))
            us = [(t-4e-6)*1e6 for t in times]
            if mode == "pre":
                ax.plot(us, vin, label="VIN", color="#565c68", lw=1)
            ax.plot(us, vout, label=f"VOUT · {mode_name}", ls=style, color=COLORS[i])
        label(ax, "Tiempo relativo (µs)", "Tensión (V)")
        ax.set_title(title)
    axes[0].legend(loc="center right")
    save(fig, "transitorios")

    fig, axes = plt.subplots(1, 2, figsize=(10, 4), layout="constrained")
    for ax, field, unit in zip(axes, ("thd_2_a_10_pct", "error_ganancia_pct"),
                               ("THD, armónicos 2–10 (%)", "Cambio de magnitud frente a AC (%)")):
        for i, (mode, (mode_name, style)) in enumerate(MODES.items()):
            rows = [r for r in table(f"{mode}/transitorio_medidas.csv") if r["caso"] != "tran_sobrecarga"]
            ax.plot(col(rows, "amplitud_mV"), col(rows, field), ls=style, color=COLORS[i], label=mode_name)
        label(ax, "Amplitud pico de VIN (mV)", unit, log=True)
    axes[0].axhline(1, color="#80838a", ls=":", label="Criterio de THD")
    axes[0].legend()
    save(fig, "distorsion")

    fig, ax = plt.subplots(figsize=(8, 4), layout="constrained")
    for i, (mode, (mode_name, style)) in enumerate(MODES.items()):
        time, vout, _ = time_data(f"{mode}/carga_escalon.tsv", (0, 100e-9))
        ax.plot([t*1e9 for t in time], vout, ls=style, color=COLORS[i], label=mode_name)
    label(ax, "Tiempo (ns)", "VOUT (V)")
    ax.set_title("Escalón de carga de 2 µA")
    ax.legend()
    save(fig, "escalon_carga")


if __name__ == "__main__":
    import os
    with tempfile.TemporaryDirectory(prefix="mpl_", dir=ROOT) as cfg:
        os.environ["MPLCONFIGDIR"] = cfg
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
        print(f"Matplotlib {matplotlib.__version__}")
        plt.rcParams.update({"font.size": 10, "axes.spines.right": False, "axes.spines.top": False,
                             "axes.grid": True, "grid.alpha": .25, "svg.fonttype": "none",
                             "svg.hashsalt": "seguidor_fuente"})
        dc()
        bode()
        transient()
