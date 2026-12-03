"""Coteja el esquema, dispositivos extraídos y RC reducida, con puertos y dimensiones."""
import hashlib
import json
from pathlib import Path
import re
import sys


def parse(path):
    data = re.sub(r"\n\+\s*", " ", path.read_text().lower())
    ports = re.search(r"^\.subckt \S+ (.+)$", data, re.M)[1].split()
    parts = [line.split() for line in data.splitlines() if re.match(r"^[xrc]\w+ ", line)]
    return ports, parts


def devices(parts, mapping):
    result = []
    for row in (part for part in parts if part[0].startswith("x")):
        params = dict(token.split("=", 1) for token in row[6:])
        result.append(dict(modelo=row[5], W_um=float(params["w"]), L_um=float(params["l"]),
                           nf=float(params.get("nf", 1)), mult=float(params.get("mult", 1)),
                           m=float(params.get("m", 1)),
                           **dict(zip("DGSB", (mapping[p] for p in row[1:5])))))
    return sorted(result, key=lambda device: device["modelo"])


def main(top):
    ports, reference = parse(Path(f"{top}.spice"))
    extracted_ports, extracted = parse(Path(f"fisico/{top}_lvs.spice"))
    rc_path = Path(f"fisico/{top}_RC.spice")
    rc_ports, rc = parse(rc_path)
    assert len(ports) == len(extracted_ports) == len(rc_ports) and set(ports) == set(extracted_ports) == set(rc_ports)
    assert all(row[0].startswith("x") for row in reference + extracted)
    resistors = [row for row in rc if row[0].startswith("r")]
    capacitors = [row for row in rc if row[0].startswith("c")]
    assert resistors and capacitors
    groups = {}
    for _, a, b, value in resistors:
        assert a != b and float(value) > 0
        group = groups.get(a, {a}) | groups.get(b, {b})
        groups.update((node, group) for node in group)
    port_of = {}
    counts = {}
    for p in ports:
        group = groups.get(p, {p})
        assert group.intersection(ports) == {p}, (p, group)
        port_of.update((node, p) for node in group)
        counts[p] = len(group)
    assert port_of.keys() >= groups.keys()
    assert all(a in port_of and b in port_of and a != b and value.endswith("f")
               and float(value[:-1]) > 0 for _, a, b, value in capacitors)
    direct = {p: p for p in ports}
    expected = devices(reference, direct)
    assert expected == devices(extracted, direct) == devices(rc, port_of)
    assert len(expected) == (2 if top == "CS_TRIODE_LOAD" else 1)
    assert all(part["B"] == part["S"] for part in expected)
    data = {
        "top": top, "orden_esquematico": ports, "orden_rc": rc_ports, "dispositivos_DGSB": expected,
        "resistores": len(resistors), "capacitores": len(capacitors),
        "nodos_por_red_al_reducir": counts,
        "rc_sha256": hashlib.sha256(rc_path.read_bytes()).hexdigest(),
    }
    Path("fisico/conectividad_rc.json").write_text(json.dumps(data, indent=2) + "\n")


if __name__ == "__main__":
    main(sys.argv[1])
