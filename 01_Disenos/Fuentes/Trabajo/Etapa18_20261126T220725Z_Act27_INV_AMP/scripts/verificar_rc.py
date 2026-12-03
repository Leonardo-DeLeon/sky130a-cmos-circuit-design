"""Comprueba puertos, dispositivos y conectividad al reducir los resistores RC."""
import hashlib
import json
import re
from collections import Counter
from pathlib import Path

FISICO = Path("fisico")
REFERENCIAS = Path(__file__).resolve().parents[1] / "referencias"


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def read_netlist(path):
    lines = path.read_text().lower().splitlines()
    headers = [line.split() for line in lines if line.startswith(".subckt ")]
    assert len(headers) == 1 and headers[0][1] == "inv"
    parts = [line.split() for line in lines if re.match(r"^[rcx]\d", line)]
    return headers[0][2:], parts


def equivalent_devices(parts, port_of):
    return Counter(tuple(port_of[node] for node in item[1:5]) + (item[5],)
                   + tuple(sorted(item[6:])) for item in parts if item[0].startswith("x"))


ports, reference = read_netlist(FISICO / "INV_lvs.spice")
rc_ports, rc = read_netlist(FISICO / "INV_RC.spice")
assert ports == rc_ports == ["input", "out", "vdd", "gnd"]

resistors = [item for item in rc if item[0].startswith("r")]
capacitors = [item for item in rc if item[0].startswith("c")]
assert resistors and capacitors
groups = {}
for _, a, b, value in resistors:
    assert float(value) > 0
    group = groups.get(a, {a}) | groups.get(b, {b})
    groups.update((node, group) for node in group)
port_of = {}
for port in ports:
    group = groups.get(port, {port})
    assert group.intersection(ports) == {port}
    port_of.update((node, port) for node in group)
assert port_of.keys() >= groups.keys()
assert all(a in port_of and b in port_of and a != b and value.endswith("f")
           and float(value[:-1]) > 0 for _, a, b, value in capacitors)
assert equivalent_devices(reference, {p: p for p in ports}) == equivalent_devices(rc, port_of)
devices = [part for part in rc if part[0].startswith("x")]
assert {(part[5], port_of[part[3]], port_of[part[4]]) for part in devices} == {
    ("sky130_fd_pr__nfet_01v8", "gnd", "gnd"),
    ("sky130_fd_pr__pfet_01v8", "vdd", "vdd"),
}
source = json.loads((REFERENCIAS / "trazabilidad.json").read_text())
assert digest(FISICO / "INV.mag") == source["layout_sha256"]
assert digest(FISICO / "INV.gds") == source["gds_sha256"]
result = {
    "top": "INV",
    "puertos": ports,
    "resistores": len(resistors),
    "capacitores": len(capacitors),
    "terminales_DSGB": {
        d[0]: dict(zip(("D", "G", "S", "B"), ({node: port_of[node]} for node in d[1:5])))
        for d in devices
    },
    "layout_sha256": source["layout_sha256"],
    "gds_sha256": source["gds_sha256"],
    "rc_sha256": digest(FISICO / "INV_RC.spice"),
}
(FISICO / "conectividad_rc.json").write_text(json.dumps(result, indent=2) + "\n")
