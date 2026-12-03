"""Traza formas de onda SVG a partir de las muestras originales de Ngspice."""
from pathlib import Path
import json
import sys

from bench import PRE
from evaluate import Wave, io, probes

PALETTE = {"pre":"#1463b4","post":"#b43d14","direct":"#68717b"}
PANELS = (("D","d"),("CLK","clk"),("EN maestro","em"),("EN esclavo","es"),
          ("Q maestro","qm"),("Qbar maestro","qmb"),("S maestro","sm"),("R maestro","rm"),
          ("S esclavo","ss"),("R esclavo","rs"),("Q","q"),("Qbar","qb"))


def plot(path, title, variants, panel, start, end):
    width, left, right, top, band = 1190,114,1148,105,52
    scale = (right-left)/(end-start)
    height = top+band*len(panel)+79
    svg = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">',
           '<rect width="100%" height="100%" fill="white"/>',
           '<style>text{font-family:DejaVu Sans,sans-serif;fill:#263044;font-size:14px}</style>',
           f'<text x="{left}" y="34" style="font-weight:bold;font-size:23px">{title}</text>',
           f'<text x="{left}" y="61">SKY130A TT · 1.8 V · 27 °C · 10 fF por salida · 0.90 V, línea discontinua</text>']
    for i,(mode,_,_) in enumerate(variants):
        x=left+180*i
        name = {"pre":"Pre-layout","post":"Post-layout RC","direct":"Reloj directo pre"}[mode]
        svg.extend((f'<path d="M{x} 80h22" stroke="{PALETTE[mode]}" stroke-width="3"/>',
                    f'<text x="{x+30}" y="85">{name}</text>'))
    foot=top+band*len(panel)
    for tick in range(9):
        t=start+(end-start)*tick/8
        x=left+(t-start)*scale
        svg.append(f'<path d="M{x:.2f} {top}V{foot}" stroke="#dce3eb"/>')
        svg.append(f'<text x="{x:.2f}" y="{foot+23}" text-anchor="middle">{t:.5g}</text>')
    for row,(label,net) in enumerate(panel):
        y=top+row*band
        yy=lambda v:y+43-19*v
        svg.append(f'<rect x="{left}" y="{y}" width="{right-left}" height="{band}" fill="#e3ebf4" fill-opacity="{.23 if row%2==0 else 0}"/>')
        svg.append(f'<text x="{left-8}" y="{y+29}" text-anchor="end">{label}</text>')
        svg.append(f'<path d="M{left} {yy(.9):.2f}H{right}" stroke="#a8bacd" stroke-dasharray="4 5"/>')
        for mode,wave,names in variants:
            window=wave.slice(start,end)
            fitted={}
            for j in range(window.start,window.stop):
                column=max(0,min(right-left,int((wave.t[j]-start)*scale)))
                voltage=wave.v[names[net]][j]
                bucket=fitted.setdefault(column,[j,j,j,j])
                bucket[1]=j
                if voltage<wave.v[names[net]][bucket[2]]:
                    bucket[2]=j
                if voltage>wave.v[names[net]][bucket[3]]:
                    bucket[3]=j
            path_points = [f"{left+(wave.t[j]-start)*scale:.2f},{yy(wave.v[names[net]][j]):.2f}"
                           for picks in fitted.values() for j in sorted(set(picks))]
            svg.append(f'<polyline points="{" ".join(path_points)}" fill="none" stroke="{PALETTE[mode]}" stroke-width="1.5"/>')
    svg.append(f'<text x="{(left+right)//2}" y="{foot+51}" text-anchor="middle">Tiempo (ns)</text>')
    path.write_text("\n".join([*svg,"</svg>"])+"\n")


def plots(run):
    variants=[]
    for mode in ("direct","pre","post"):
        if not (run/mode/"functional").exists():
            continue
        nodes=json.loads((run/"fisico/sondas_rc.json").read_text()) if mode=="post" else PRE
        waves=Wave(run/mode/"functional/ondas.tsv.gz")
        variants.append((mode,waves,dict(io("c00"),**probes(mode,"c00",nodes))))
    final=[item for item in variants if item[0]!="direct"]
    plot(run/"transitorio_pre_post.svg","Capturas y retención del Flip-Flop D",final,PANELS,0,205)
    plot(run/"flanco_pre_post.svg","Captura de uno y asentamiento de las salidas",final,PANELS,38,46)
    plot(run/"fases_pre_post.svg","Habilitaciones en ambos flancos de reloj",variants,
         [item for item in PANELS if item[1] in ("clk","em","es","q","qb")],39.5,53)
    plot(run/"arranque_pre_post.svg","Arranque y sincronización por el primer flanco",final,
         [item for item in PANELS if item[1] in ("d","clk","qm","q","qb")],0,27)


if __name__=="__main__":
    plots(Path(sys.argv[1]))
