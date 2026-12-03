"""Coteja MOS y MIM con el esquema tras contraer solo los resistores de la extracción."""
from collections import Counter
import json
from pathlib import Path
import re


def join_lines(text):
    return re.sub(r"\n\+\s*", " ", text)


def parse(text):
    lines = [line.split() for line in join_lines(text).splitlines()]
    ports = next(line[2:] for line in lines if line and line[0] == ".subckt")
    devices = [line for line in lines if line and line[0].lower().startswith("x")]
    return ports, devices


def device(row):
    idx = next(i for i, token in enumerate(row) if token.startswith("sky130"))
    props = {k.lower(): float(v) for k, v in (token.split("=") for token in row[idx+1:])}
    return row[1:idx], row[idx], props


def key(row, roots=None, symmetric=True):
    terminals, model, props = device(row)
    d = [(roots[p] if roots is not None else p) for p in terminals]
    if len(d) == 4 and symmetric:
        d[0], d[2] = sorted((d[0], d[2]))
    dims = tuple(props[k] for k in ("w", "l"))
    return model, dims, tuple(d)


def validate(folder, top):
    source = folder / f"{top}.spice"
    physical = folder / "fisico"
    rc_path = physical / f"{top}_RC.spice"
    lvs_path = physical / f"{top}_lvs.spice"
    reference = parse(source.read_text())
    lvs = parse(lvs_path.read_text())
    raw = rc_path.read_text()
    rc = parse(raw)
    ports = reference[0]
    assert ports == lvs[0] == rc[0] == ["VINP", "VINN", "VOUT", "VDD", "GND", "IREF"]
    canonical = Counter(key(row) for row in reference[1])
    assert canonical == Counter(key(row) for row in lvs[1])
    assert len(reference[1]) == 13
    groups = {}
    resistors = [line.split() for line in raw.splitlines() if re.match(r"^R\d+ ", line)]
    capacitors = [line.split() for line in raw.splitlines() if re.match(r"^C\d+ ", line)]
    for _, a, b, value in resistors:
        assert a != b and float(value) > 0
        group = groups.get(a, {a}) | groups.get(b, {b})
        groups.update((node, group) for node in group)
    nodes = [*ports, "NX", "N1", "TAIL"]
    root = {}
    counts = {}
    for p in nodes:
        group = groups.get(p, {p})
        assert group.intersection(nodes) == {p}, (p, group)
        root.update((node, p) for node in group)
        counts[p] = len(group)
    assert root.keys() >= groups.keys()
    assert len(resistors) > 12 and len(capacitors) > 12
    assert all(a in root and b in root and a != b and v.endswith("f") and float(v[:-1]) > 0
               for _, a, b, v in capacitors)
    assert canonical == Counter(key(row, root) for row in rc[1])
    # Desambigua unidades paralelas a partir de la posición de cada puerta en res.ext.
    rnodes = {m[1]: int(m[2]) for m in re.finditer(
        r'^rnode "([^"]+)" \S+ \S+ (-?\d+) ', (physical/f"{top}.res.ext").read_text(), re.M)}
    by_key = {}
    for row in rc[1]:
        by_key.setdefault(key(row, root), []).append(row)
    for rows in by_key.values():
        if len(rows) > 1:
            rows.sort(key=lambda row: rnodes[row[2]])
    assignments = {}
    normalized = {}
    swaps = {}
    for expected in reference[1]:
        row = by_key[key(expected)].pop(0).copy()
        model = device(row)[1]
        variant = row[0]
        if len(device(row)[0]) == 4 and key(row, root, False) != key(expected, symmetric=False):
            row[1], row[3] = row[3], row[1]
            renames = {"ad": "as", "as": "ad", "pd": "ps", "ps": "pd", "nrd": "nrs", "nrs": "nrd"}
            row[6:] = [f"{renames.get(k,k)}={v}" for k, v in (token.split("=") for token in row[6:])]
            swaps[variant] = expected[0]
        assert key(row, root, False) == key(expected, symmetric=False)
        _, _, properties = device(row)
        ideal = device(expected)[2]
        if len(device(row)[0]) == 4:
            assert all(properties[prop] == ideal[prop] for prop in ("ad", "as", "pd", "ps"))
        assignments[expected[0].lower()] = dict(element=variant.lower(), model=model)
        normalized[variant] = " ".join(row)
    sim_text = "\n".join(normalized.get(line.split()[0], line) if line.strip() else line
                         for line in raw.splitlines()) + "\n"
    sim_path = physical / f"{top}_RC_sim.spice"
    sim_path.write_text(sim_text)
    passive = r"^[RC]\d+ .+$"
    assert re.findall(passive, raw, re.M) == re.findall(passive, sim_text, re.M)
    report = dict(puertos=ports, resistores=len(resistors), capacitores_parasitos=len(capacitors),
                  mos=12, mim=1, nodos_RC_por_red=counts, permutas_D_S=swaps,
                  correspondencia=assignments)
    (physical/"cotejo_rc.json").write_text(json.dumps(report, indent=2)+"\n")
    print(json.dumps(report, indent=2))
    return assignments


if __name__ == "__main__":
    validate(Path.cwd(), "OPAMP_2STAGE")
