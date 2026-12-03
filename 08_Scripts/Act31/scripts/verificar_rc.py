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
    return sorted(result, key=lambda device: device["G"])


def orient(candidate, expected):
    result = []
    swaps = set()
    for device, target in zip(candidate, expected):
        if (device["D"], device["S"]) == (target["S"], target["D"]):
            device = dict(device, D=device["S"], S=device["D"])
            swaps.add(device["G"])
        result.append(device)
    assert result == expected, (result, expected)
    return swaps


def assign_spice_orientation(source, output, mapping, swaps):
    """Preserva el RC físico. Permuta terminales simétricos y sus propiedades."""
    lines = []
    for line in source.read_text().splitlines():
        tokens = line.split()
        if tokens and re.match(r"^x\w+$", tokens[0], re.I) and mapping[tokens[2].lower()] in swaps:
            assert not any(token.startswith("+") for token in tokens)
            tokens[1], tokens[3] = tokens[3], tokens[1]
            rename = {"ad": "as", "as": "ad", "pd": "ps", "ps": "pd",
                      "nrd": "nrs", "nrs": "nrd"}
            props = [token.split("=", 1) for token in tokens[6:]]
            tokens[6:] = [f"{rename.get(key.lower(), key)}={value}" for key, value in props]
            line = " ".join(tokens)
        lines.append(line)
    output.write_text("\n".join(lines) + "\n")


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
    lvs_swaps = orient(devices(extracted, direct), expected)
    rc_swaps = orient(devices(rc, port_of), expected)
    oriented = Path(f"fisico/{top}_RC_sim.spice")
    if rc_swaps:
        assert not re.search(r"^\+", rc_path.read_text(), re.M)
    assign_spice_orientation(rc_path, oriented, port_of, rc_swaps)
    _, sim = parse(oriented)
    original = next(row for row in rc if row[0].startswith("x"))
    normalized = next(row for row in sim if row[0].startswith("x"))
    props_original = dict(token.split("=", 1) for token in original[6:])
    props_sim = dict(token.split("=", 1) for token in normalized[6:])
    for key_d, key_s in (("ad", "as"), ("pd", "ps"), ("nrd", "nrs")):
        before = props_original.get(key_d), props_original.get(key_s)
        after = props_sim.get(key_d), props_sim.get(key_s)
        assert after == (before[::-1] if rc_swaps else before)
    assert devices(sim, port_of) == expected
    assert [r for r in sim if not r[0].startswith("x")] == [r for r in rc if not r[0].startswith("x")]
    assert expected == [dict(modelo="sky130_fd_pr__pfet_01v8", W_um=8., L_um=2.,
                            nf=1., mult=1., m=1., D="vout", G="vbias", S="vdd", B="vdd")]
    assert ports == extracted_ports == rc_ports == ["vbias", "vout", "vdd", "gnd"]
    data = {
        "top": top, "orden_esquematico": ports, "orden_rc": rc_ports, "dispositivos_DGSB": expected,
        "resistores": len(resistors), "capacitores": len(capacitors),
        "nodos_por_red_al_reducir": counts,
        "permutaciones_lvs_por_puerta": sorted(lvs_swaps),
        "permutaciones_rc_por_puerta": sorted(rc_swaps),
        "rc_sim_sha256": hashlib.sha256(oriented.read_bytes()).hexdigest(),
        "rc_sha256": hashlib.sha256(rc_path.read_bytes()).hexdigest(),
    }
    Path("fisico/conectividad_rc.json").write_text(json.dumps(data, indent=2) + "\n")


if __name__ == "__main__":
    main(sys.argv[1])
