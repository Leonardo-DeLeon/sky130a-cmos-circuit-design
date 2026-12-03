"""Demuestra la topología, puertos y propiedades antes de simular la red RC."""
from collections import Counter, defaultdict
import json
from pathlib import Path
import re
import sys

PORTS = ["VDD", "GND", "OUT"]
NETWORKS = [*PORTS, "N1", "N2", "N3", "N4", "N5"]
MODELS = ["sky130_fd_pr__nfet_01v8", "sky130_fd_pr__pfet_01v8"]
LEAF = ["input", "VDD", "GND", "out"]


def blocks(path):
    text = re.sub(r"\n\+\s*", " ", path.read_text())
    return {header.split()[0]: (header.split()[1:], [line.split() for line in body.splitlines()
                                                    if line and not line.startswith("*")])
            for header, body in re.findall(r"^\.subckt ([^\n]*)\n(.*?)^\.ends\b", text, re.M|re.S)}


def properties(tokens):
    props = dict(token.lower().split("=") for token in tokens)
    return tuple(float(props[k]) for k in ("w","l","ad","as","pd","ps"))


def device(row, translate):
    d,g,s,b = (translate(token) for token in row[1:5])
    model = row[5]
    assert model in MODELS
    return (model,d,g,s,b,*properties(row[6:]))


def expected(ref):
    ports, instances = ref["RING5"]
    leaves, cells = ref["inver"]
    assert ports == PORTS and leaves == LEAF
    rows = [(f"x{i}", f"N{5 if i==1 else i-1}", f"N{i}") for i in range(1,6)]
    rows += [(f"xbuf{i}", "N5", "OUT") for i in range(1,4)]
    assert instances == [[name, i, "VDD", "GND", o, "inver"] for name,i,o in rows]
    result = Counter()
    for _, i, o in rows:
        node = dict(zip(LEAF, (i, "VDD", "GND", o)))
        result.update(device(row,node.__getitem__) for row in cells)
    assert len(cells) == 2 and sum(result.values()) == 16
    return result


def inspect(run, check_gds=False):
    folder = run / "fisico"
    target = expected(blocks(run/"xschem/RING5.spice"))
    ports, bare = blocks(folder/"RING5_lvs.spice")["RING5_FLAT"]
    assert ports == PORTS
    assert Counter(device(row, str) for row in bare) == target
    ports, extracted = blocks(folder/"RING5_RC.spice")["RING5_FLAT"]
    assert ports == PORTS
    groups = {}
    capacitors = []
    resistors = []
    mos = []
    for row in extracted:
        symbol, *fields = row
        if symbol.startswith("R"):
            a,b,r = fields
            assert a != b and float(r) > 0
            group = groups.get(a,{a}) | groups.get(b,{b})
            groups.update((n,group) for n in group)
            resistors.append((a,b,float(r)))
        elif symbol.startswith("C"):
            a,b,c = fields
            assert a != b and c.endswith("f") and float(c[:-1]) > 0
            capacitors.append((a,b,float(c[:-1])))
        elif symbol.startswith("X"):
            mos.append(row)
        else:
            raise ValueError(row)
    assert resistors and capacitors
    root = {}
    members = {}
    for net in NETWORKS:
        group = groups.get(net, {net})
        assert group.intersection(NETWORKS) == {net}
        root.update((elem,net) for elem in group)
        members[net] = sorted(group)
    assert root.keys() >= groups.keys()
    assert Counter(device(row,root.__getitem__) for row in mos) == target
    ctot = defaultdict(float)
    for a,b,c in capacitors:
        ctot["–".join(sorted((root[a],root[b])))] += c
    rtot = defaultdict(float)
    for a,b,resistance in resistors:
        assert root[a] == root[b]
        rtot[root[a]] += resistance
    result = dict(puertos=ports, mos=16, pares=[dict(d=d,g=g,s=s,b=b,modelo=m,cantidad=n)
                  for (m,d,g,s,b,*_),n in sorted(target.items())],
                  nodos_por_red={k:len(v) for k,v in members.items()},
                  resistores=len(resistors), capacitores=len(capacitors),
                  suma_resistencias_por_red_ohm=rtot, maxima_resistencia_segmento_ohm=max(r for _,_,r in resistors),
                  capacitancia_agrupada_fF=dict(sorted(ctot.items())))
    if check_gds:
        pins, rows = blocks(folder/"reimportado/RING5_gds_lvs.spice")["RING5_FLAT"]
        assert pins == PORTS and Counter(device(row,str) for row in rows) == target
        result["gds_reimportado_topologia_y_propiedades"] = True
    report = "cotejo_gds.json" if check_gds else "cotejo_rc.json"
    (folder/report).write_text(json.dumps(result, indent=2)+"\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    inspect(Path.cwd(), "--gds" in sys.argv)
