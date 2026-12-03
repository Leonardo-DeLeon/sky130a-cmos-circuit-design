"""Coteja la red RC con la extracción de dispositivos y valida las sondas."""
from collections import Counter, defaultdict
from pathlib import Path
import json
import re
import sys

PORTS = ("d","clk","q","qbar","vdd","gnd")
RC_PROBES = dict(em="en_m",es="en_s",qm="qm",qmb="master.qbar",
                 sm="master.s",rm="master.r",ss="slave.s",rs="slave.r")


def subcircuits(path):
    chunks = re.findall(r"(?ims)^\.subckt\s+(\S+) ([^\n]+)\n(.*?)^\.ends",path.read_text().lower())
    return {name:(tuple(ports.split()),[line.split() for line in elements.splitlines()
                                      if line and line[0] in "xrc"])
            for name,ports,elements in chunks}


def flatten(subckts, name, current=None, scope=""):
    ports,rows = subckts[name]
    current = dict(zip(ports,PORTS)) if current is None else current
    for row in rows:
        if row[5].startswith("sky130_fd_pr__"):
            yield (row[5],tuple(current.get(pin,scope+pin) for pin in row[1:5]),tuple(row[-2:]))
        else:
            subckt = row[-1]
            local_map = dict(zip(subckts[subckt][0], (current.get(pin,scope+pin) for pin in row[1:-1])))
            yield from flatten(subckts,subckt,local_map,scope+row[0][1:]+".")


def collapse(rows):
    neighbors = defaultdict(set)
    for row in rows:
        if row[0].startswith("r"):
            first,second = row[1:3]
            assert float(row[3])>0, row
            neighbors[first].add(second)
            neighbors[second].add(first)
        elif row[0].startswith("x"):
            for node in row[1:5]:
                neighbors[node]
    anchors = (*PORTS,*RC_PROBES.values())
    assert all(node in neighbors for node in anchors)
    components = {}
    for root in (*anchors,*sorted(neighbors)):
        if root in components:
            continue
        queue=[root]
        while queue:
            node=queue.pop()
            if node in components:
                continue
            components[node]=root
            queue.extend(neighbors[node]-components.keys())
    assert all(components[node] == node for node in anchors)
    devices = [(row[5],tuple(components[pin] for pin in row[1:5]),tuple(row[-2:]))
               for row in rows if row[0].startswith("x")]
    return devices,components


def canonical(first, second):
    """Refina colores compartidos de nodos por topología y tipo de terminal."""
    stable_labels = {n:n for n in (*PORTS,*RC_PROBES.values())}
    stable_labels["master/qbar"] = "master.qbar"
    graphs, colors = [], []
    for mos in (first,second):
        graph=defaultdict(list)
        for index,(model,(d,g,s,b),size) in enumerate(mos):
            device=("mos",index)
            for terminal,node in (("sd",d),("g",g),("sd",s),("b",b)):
                graph[device].append((terminal,node))
                graph[node].append((terminal,device))
        graphs.append(graph)
        colors.append({node:("mos",mos[node[1]][0],mos[node[1]][2]) if isinstance(node,tuple)
                       else ("net",stable_labels.get(node,"")) for node in graph})
    color_ids = {color:i for i,color in enumerate(sorted(set(colors[0].values())|set(colors[1].values())))}
    colors = [{node:color_ids[tag] for node,tag in palette.items()} for palette in colors]
    for _ in range(len(graphs[0])):
        tags = [{node:(palette[node],tuple(sorted((role,palette[other]) for role,other in edges)))
                 for node,edges in graph.items()} for palette,graph in zip(colors,graphs)]
        tag_ids = {tag:i for i,tag in enumerate(sorted(set(tags[0].values())|set(tags[1].values())))}
        new = [{node:tag_ids[tag] for node,tag in palette.items()} for palette in tags]
        if new == colors:
            break
        colors = new
    assert Counter(colors[0].values()) == Counter(colors[1].values()), "Topología RC divergente"
    assert all(len(set(palette[n] for n in palette if isinstance(n,str))) ==
               sum(isinstance(n,str) for n in palette) for palette in colors), "Nodos con identidad ambigua"
    normalized=[]
    for mos,palette in zip((first,second),colors):
        normalized.append(Counter((model,tuple(sorted((palette[d],palette[s]))),
                                   palette[g],palette[b],size) for model,(d,g,s,b),size in mos))
    assert normalized[0]==normalized[1], "Terminales RC divergentes"
    return sum(isinstance(n,str) for n in colors[0])


def verify(folder):
    cell = "dff_ms"
    hier=subcircuits(folder/"DFF_MS_lvs.spice")
    assert tuple(hier[cell][0])==PORTS
    assert tuple(hier["latch_d"][0])==("d","en","q","qbar","vdd","gnd")
    top = {row[0]:row[1:] for row in hier[cell][1]}
    assert top["xmaster"] == "d en_m qm master/qbar vdd gnd latch_d".split()
    assert top["xslave"] == "qm en_s q qbar vdd gnd latch_d".split()
    assert top["xenablem"] == "clk dly6 en_m vdd gnd nor2_compact".split()
    assert top["xenables"] == "clk dly6 en_s vdd gnd and2_compact".split()
    for index in range(1,7):
        assert top[f"xclock{index}"] == ["clk" if index==1 else f"dly{index-1}",f"dly{index}","vdd","gnd","inv"]
    assert {row[0]:row[1:] for row in hier["latch_d"][1]} == {
        "xgates":"d en s vdd gnd and2_compact".split(),
        "xgater":"db en r vdd gnd and2_compact".split(),
        "xnotd":"d db vdd gnd inv".split(),
        "xsr":"s r q qbar vdd gnd latch_sr".split(),
    }
    assert {r[0]:r[1:] for r in hier["latch_sr"][1]} == {
        "xnor_q":"r qbar q vdd gnd nor2_compact".split(),
        "xnor_qbar":"s q qbar vdd gnd nor2_compact".split(),
    }
    reference=list(flatten(hier,cell))
    ports, rows=subcircuits(folder/"DFF_MS_RC.spice")[cell+"_rc"]
    assert ports==PORTS
    extracted,components=collapse(rows)
    counts=Counter(row[0][0] for row in rows)
    assert counts["x"]==len(reference)==66 and counts["r"]>0 and counts["c"]>0
    bodies = Counter()
    for model,(_,_,_,body),_ in extracted:
        kind = "n" if "nfet" in model else "p"
        assert body == ("gnd" if kind=="n" else "vdd")
        bodies[kind]+=1
    nodes=canonical(reference,extracted)
    summary=dict(ports=PORTS,mos=counts["x"],resistors=counts["r"],capacitors=counts["c"],
                 resistive_nodes=len(components), dc_nets=nodes, body=bodies,
                 identical_after_resistance_collapse=True)
    (folder/"conectividad_rc.json").write_text(json.dumps(summary,indent=2)+"\n")
    (folder/"sondas_rc.json").write_text(json.dumps(RC_PROBES,indent=2)+"\n")
    print(summary)


if __name__=="__main__":
    verify(Path(sys.argv[1]))
