"""Gráficas SVG de las ondas originales pre y post-layout."""
from html import escape
import json
from pathlib import Path
import sys

from bench import PRE
from evaluate import Wave

PALETTE = ("#136b84","#ba492a","#276643")


def plot(path, title, start, end, sources, panels):
    width,left,right,top,row = 1150,110,1125,84,80
    height = top+len(panels)*row+56
    svg=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">',
         '<rect width="100%" height="100%" fill="white"/>',
         f'<text x="33" y="36" font-family="sans-serif" font-size="24">{escape(title)}</text>',
         '<text x="33" y="63" font-family="sans-serif" font-size="15" fill="#304651">Línea continua · pre-layout    Línea discontinua · post-layout RC</text>']
    xx = lambda t: left+(t-start)*(right-left)/(end-start)
    for column in range(9):
        t=start+(end-start)*column/8
        x=xx(t)
        svg.append(f'<line x1="{x:g}" x2="{x:g}" y1="{top}" y2="{height-47}" stroke="#dbe3e9"/>')
        svg.append(f'<text x="{x:g}" y="{height-24}" text-anchor="middle" font-family="sans-serif" font-size="13">{t:.3g}</text>')
    svg.append(f'<text x="{right}" y="{height-5}" text-anchor="end" font-family="sans-serif" font-size="13">Tiempo (ns)</text>')
    for i,group in enumerate(panels):
        base=top+row*(i+1)-13
        yy=lambda voltage: base - voltage*30
        svg.append(f'<line x1="{left}" x2="{right}" y1="{yy(.90)}" y2="{yy(.90)}" stroke="#b7c5ce" stroke-dasharray="2 4"/>')
        for index,(key,label) in enumerate(group):
            color=PALETTE[index]
            svg.append(f'<text x="20" y="{base-20*(len(group)-index)}" fill="{color}" font-family="sans-serif" font-size="15">{escape(label)} (V)</text>')
            for post,(wave,signals) in enumerate(sources):
                inds=wave.window(start,end)
                step=max(1,len(inds)//4200)
                selected=set(inds[::step])
                if step>1:
                    # Mantiene los extremos locales para conservar pulsos angostos.
                    for first in inds[::step]:
                        part=range(first,min(first+step,inds.stop))
                        for extreme in (min,max):
                            selected.add(extreme(part,key=lambda index:signals[key][index]))
                points=" ".join(f"{xx(wave.t[j]):.2f},{yy(signals[key][j]):.2f}" for j in sorted(selected))
                dash=' stroke-dasharray="5 4"' if post else ""
                svg.append(f'<polyline fill="none" stroke="{color}" stroke-width="1.5"{dash} points="{points}"/>')
    svg.append("</svg>")
    path.write_text("\n".join(svg)+"\n")


def render(run):
    post=json.loads((run/"fisico"/"sondas_rc.json").read_text())
    for title,file,folder,key,limits,panels in (
        ("JK completo · secuencia de 17 flancos","secuencia_pre_post.svg","functional","func",(0,464),
         ((("j","J"),("k","K")),(("clk","CLK"),),(("q","Q"),("qbar","Qbar")),(("d","D JK"),))),
        ("Toggle · un cruce por salida en cada flanco activo","toggle_pre_post.svg","functional","func",(170,327),
         ((("clk","CLK"),),(("q","Q"),("qbar","Qbar")),(("d","D JK"),))),
        ("SET · pulso bajo en D JK durante el aislamiento del maestro","glitch_SET_pre_post.svg","functional","func",(75.5,83.5),
         ((("clk","CLK"),),(("d","D JK"),),(("q","Q"),("qbar","Qbar")),(("em","EN M"),("es","EN S")))),
        ("Separación de las fases del reloj","fases_pre_post.svg","functional","func",(192,198),
         ((("clk","CLK"),),(("em","EN M"),("es","EN S")),(("sm","S M"),("rm","R M")),(("ss","S S"),("rs","R S")))),
        ("Arranque por rampa de alimentación y captura SET","arranque_pre_post.svg","startup","boot1",(0,81),
         ((("clk","CLK"),),(("q","Q"),("qbar","Qbar")),(("d","D JK"),))),
    ):
        sources=[]
        for mode,probes in (("pre",PRE),("post",post)):
            wave=Wave(run/mode/folder)
            sources.append((wave,wave.choose(key,probes)))
        plot(run/file,title,*limits,sources,panels)


if __name__=="__main__":
    render(Path(sys.argv[1]))
