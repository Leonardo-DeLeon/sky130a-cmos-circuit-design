"""Genera tablas comparables y gráficas estáticas de las ondas conservadas."""
from bisect import bisect_left, bisect_right
import csv
from html import escape
import json
from pathlib import Path
import sys

from evaluate import Waves, write_csv

PANELS = (("clk","CLK"),("rst","RST"),("q3","Q3"),("q2","Q2"),("q1","Q1"),("q0","Q0"))
COLORS = {"pre":"#215e9a","post":"#a0481d"}


def plot(path, title, span, sources, panels=PANELS):
    lo,hi = span
    left,right,top,row = 83,1150,91,64
    height = top+row*len(panels)+49
    x = lambda t: left+(right-left)*(t-lo)/(hi-lo)
    fig = [f'<svg xmlns="http://www.w3.org/2000/svg" width="1174" height="{height}" viewBox="0 0 1174 {height}">',
           '<rect width="100%" height="100%" fill="white"/>',
           f'<g font-family="sans-serif"><text x="24" y="34" font-size="22">{escape(title)}</text>',
           '<text x="24" y="61" font-size="15">TT · 1.8 V · 27 °C · 10 fF por salida</text>']
    for index,(mode,_) in enumerate(sources):
        label = "Pre-layout" if mode=="pre" else "Post-layout RC"
        fig.append(f'<text x="{810+index*147}" y="61" font-size="15" fill="{COLORS[mode]}">{label}</text>')
    for i in range(9):
        t=lo+(hi-lo)*i/8
        u=x(t)
        fig.append(f'<path d="M{u:g},{top-9} V{height-46}" stroke="#d8e0e7"/>')
        fig.append(f'<text x="{u:g}" y="{height-27}" text-anchor="middle" font-size="12">{t:.4g}</text>')
    fig.append(f'<text x="{right}" y="{height-7}" text-anchor="end" font-size="13">Tiempo (ns)</text>')
    for index,(key,label) in enumerate(panels):
        base = top+(index+1)*row-19
        voltage = lambda value: base-value*23.2
        fig.append(f'<text x="48" y="{base-16}" text-anchor="middle" font-size="15">{escape(label)}</text>')
        for value in (0,.9,1.8):
            y=voltage(value)
            fig.append(f'<path d="M{left},{y:g} H{right}" stroke="#cad2db" stroke-dasharray="3 4"/>')
            fig.append(f'<text x="{left-6}" y="{y+3:g}" text-anchor="end" font-size="8">{value:g} V</text>')
        for mode,wave in sources:
            first,last = bisect_left(wave.time,lo),bisect_right(wave.time,hi)
            hop = max(1,(last-first)//850)
            values=wave.values[key]
            selected = set(range(first,last,hop))
            for start in range(first,last,hop):
                block=range(start,min(start+hop,last))
                selected.update((min(block,key=values.__getitem__),max(block,key=values.__getitem__)))
            points = [(lo,wave.at(key,lo)),*((wave.time[j],values[j]) for j in sorted(selected)),(hi,wave.at(key,hi))]
            poly = " ".join(f"{x(t):.2f},{voltage(v):.2f}" for t,v in points)
            dash = ' stroke-dasharray="5 3"' if mode=="post" and len(sources)>1 else ""
            fig.append(f'<polyline fill="none" stroke="{COLORS[mode]}" stroke-width="1.5"{dash} points="{poly}"/>')
    fig.append("</g></svg>")
    path.write_text("\n".join(fig)+"\n")


def table(run):
    rows=[]
    for current in range(16):
        next_code=(current+1)%16
        t0,t1=1,current&1
        t2=t1 & ((current>>1)&1)
        t3=t2 & ((current>>2)&1)
        rows.append(dict(decimal=current,Q=f"{current:04b}",T0=t0,T1=t1,T2=t2,T3=t3,
                         next_RST_0=f"{next_code:04b}",next_RST_1="0000"))
    write_csv(run/"tabla_conteo.csv",rows)


def summary(run):
    all_metrics, all_edges = {}, {}
    for mode in ("pre","post"):
        folder=run/mode/"nominal"
        captures=list(csv.DictReader((folder/"captura.csv").open()))
        all_edges[mode] = captures
        stats=json.loads((folder/"temporizacion.json").read_text())
        for bit in range(4):
            for direction in (0,1):
                delays=[float(row[f"q{bit}_delay_ns"]) for row in captures[2:]
                        if row[f"q{bit}_delay_ns"] and int(row["expected"][-1-bit])==direction]
                stats[f"clk_to_q{bit}_{'rise' if direction else 'fall'}_ns"] = dict(
                    min=min(delays), max=max(delays),samples=len(delays))
        for key in ("settle_ns","bit_span_ns",*(f"q{bit}_settle_ns" for bit in range(4))):
            values=[float(row[key]) for row in captures[2:] if row[key]]
            stats[key] = dict(min=min(values),max=max(values),samples=len(values))
        all_metrics[mode]=stats
    rows=[]
    for key,before in all_metrics["pre"].items():
        after=all_metrics["post"][key]
        rows.append(dict(metric=key,pre_min_ns=before["min"],pre_max_ns=before["max"],
                         post_min_ns=after["min"],post_max_ns=after["max"],
                         delta_max_ns=after["max"]-before["max"],
                         n_pre=before["samples"],n_post=after["samples"]))
    write_csv(run/"comparacion_temporal.csv",rows)
    states=[]
    for before,after in zip(all_edges["pre"],all_edges["post"]):
        states.append(dict(edge=before["edge"],clock_ns=before["clock_ns"],reset=before["reset"],
                           expected=before["expected"],pre=before["observed"],post=after["observed"],
                           settle_pre_ns=before["settle_ns"],settle_post_ns=after["settle_ns"]))
    write_csv(run/"secuencia_comparada.csv",states)


def render(run):
    sources = [(mode,Waves(run/mode/"nominal")) for mode in ("pre","post")]
    for mode,wave in sources:
        plot(run/mode/f"secuencia_{mode}.svg","Contador síncrono de 4 bits · secuencia nominal",
             (0,wave.case["stop"]),[(mode,wave)])
    plot(run/"acarreos_pre_post.svg","Acarreo de 0111 a 1000 · detalle del asentamiento",
         (255,270),sources)
    plot(run/"desbordamiento_pre_post.svg","Desbordamiento de 1111 a 0000",
         (462,480),sources)
    plot(run/"fases_pre_post.svg","Reloj local y fases del bit 3 · detalle de 0111 a 1000",
         (257,266),sources,(("clk","CLK"),("clk3","CLK3"),("em3","EN M"),("es3","EN S"),("q3","Q3")))
    startup=[(mode,Waves(run/mode/"arranque_fijo")) for mode in ("pre","post")]
    plot(run/"arranque_pre_post.svg","Arranque con alimentación fija y RESET posterior",
         (0,75),startup)
    table(run)
    summary(run)


if __name__=="__main__":
    render(Path(sys.argv[1]))
