"""Comprueba el orden de puertos y el mapeo físico antes y después de extraer RC."""
from collections import Counter, defaultdict
from pathlib import Path
import json
import re

PHYSICAL = Path("fisico")
PORTS = "s r q qbar vdd gnd".split()


def subckt(text, name):
    body = re.search(rf"(?ims)^\.subckt {name} (.*?)\n(.*?)^\.ends", text)
    ports = body[1].lower().split()
    elements = [line.lower().split() for line in body[2].splitlines()
                if line and line[0].lower() in "xrc"]
    return ports, elements


def key(row):
    return (row[5], tuple(sorted((row[1], row[3]))), row[2], row[4])


hierarchical = (PHYSICAL / "LATCH_SR_lvs.spice").read_text()
leaf_ports, leaf_elements = subckt(hierarchical, "NOR2_COMPACT")
ports, elements = subckt(hierarchical, "LATCH_SR")
assert ports == PORTS and leaf_ports == "a b z vdd gnd".split()
expected = {"xnor_q": "r qbar q vdd gnd nor2_compact".split(),
            "xnor_qbar": "s q qbar vdd gnd nor2_compact".split()}
assert {row[0]: row[1:] for row in elements} == expected
reference = []
for instance in elements:
    mapping = dict(zip(leaf_ports, instance[1:6]))
    for row in leaf_elements:
        targets = [mapping.get(node, f"{instance[0]}/{node}") for node in row[1:5]]
        reference.append([row[0], *targets, row[5]])

ports, rc = subckt((PHYSICAL / "LATCH_SR_RC.spice").read_text(), "LATCH_SR_RC")
assert ports == PORTS
graph = defaultdict(set)
devices = [row for row in rc if row[0].startswith("x")]
resistors = [row for row in rc if row[0].startswith("r")]
capacitors = [row for row in rc if row[0].startswith("c")]
for _, first, second, value in resistors:
    assert float(value) > 0
    graph[first].add(second)
    graph[second].add(first)
for row in devices + capacitors:
    for node in row[1:(5 if row in devices else 3)]:
        graph[node]
components = {}
for root in [*PORTS, *sorted(graph)]:
    if root in components:
        continue
    pending = [root]
    while pending:
        node = pending.pop()
        if node in components:
            continue
        components[node] = root
        pending.extend(graph[node] - components.keys())
assert all(components.get(port) == port for port in PORTS), components
mapped = [[row[0], *(components[node] for node in row[1:5]), row[5]] for row in devices]
for row in mapped:
    assert row[4] == ("gnd" if "__nfet_" in row[5] else "vdd")
# Los dos nodos PMOS intermedios se identifican por la puerta de su transistor superior.
for branch, input_pin in [("xnor_q", "r"), ("xnor_qbar", "s")]:
    _, terminals, _, _ = next(key(row) for row in mapped
                               if row[2] == input_pin and "__pfet_" in row[5])
    middle = next(node for node in terminals if node != "vdd")
    for row in mapped:
        for index in (1, 3):
            if row[index] == middle:
                row[index] = f"{branch}/a_88_188#"
assert Counter(map(key, mapped)) == Counter(map(key, reference)), (mapped, reference)
assert len(devices) == 8 and resistors and capacitors

result = dict(puertos=ports, nor2=expected, MOS=len(devices), R=len(resistors),
              C=len(capacitors), nets_RC_colapsados=len(set(components.values())),
              terminales_MOS_RC=[key(row) for row in mapped])
print(json.dumps(result, indent=2))
