"""Verifica interfaces y deriva los bancos de caracterización de los netlists reales."""
import re
import sys
from pathlib import Path

PORTS = "S R Q Qbar VDD GND".lower().split()


def statement(text, directive):
    return re.search(rf"(?im)^{directive} .*", text).group().split()


def check_subckt(text, name, ports):
    actual = statement(text, rf"\.subckt {name}")[2:]
    assert [pin.lower() for pin in actual] == ports, (name, actual, ports)


mode = sys.argv[1]
bench = Path("TB_LATCH_SR.spice").read_text()
reference = Path("LATCH_SR.spice").read_text()
check_subckt(reference, "LATCH_SR", PORTS)
nor_ports = "a b z vdd gnd".split()
nor = re.search(r"(?ims)^\.subckt nor2_compact .*?^\.ends[^\n]*", reference)[0]
check_subckt(nor, "NOR2_COMPACT", nor_ports)
expected = {
    "xq": "r qbar q vdd gnd nor2_compact".split(),
    "xqbar": "s q qbar vdd gnd nor2_compact".split(),
}
top = re.search(r"(?ims)^\.subckt latch_sr .*?^\.ends[^\n]*", reference)[0]
found = {parts[0]: parts[1:] for line in top.lower().splitlines()
         if line.startswith("x") for parts in [line.split()]}
assert found == expected, found
mos = [line.lower().split() for line in nor.splitlines() if line[0:1].lower() == "x"]
for kind, bulk in [("nfet", "gnd"), ("pfet", "vdd")]:
    devices = [row for row in mos if f"sky130_fd_pr__{kind}_01v8" == row[5]]
    assert len(devices) == 2 and all(row[4] == bulk for row in devices), devices
assert statement(bench, "xdut")[1:] == "S R Q Qbar VDD 0 LATCH_SR".split()
for cap, node in [("CQ", "Q"), ("CQB", "Qbar")]:
    assert statement(bench, cap)[1:4] == [node, "0", "10f"]

if mode == "post":
    extracted = Path("fisico/LATCH_SR_RC.spice").read_text()
    check_subckt(extracted, "LATCH_SR_RC", PORTS)
    assert len(re.findall(r"(?im)^r\S+\s", extracted)) > 0
    assert len(re.findall(r"(?im)^c\S+\s", extracted)) > 0
    bench = re.sub(r"(?ims)^\.subckt latch_sr .*?^\.ends[^\n]*\n", "", bench)
    bench = re.sub(r"(?ims)^\.subckt nor2_compact .*?^\.ends[^\n]*\n", "", bench)
    bench = re.sub(r"(?im)^(xdut .* )latch_sr\s*$", r"\g<1>LATCH_SR_RC", bench)
    bench = re.sub(r"(?im)^\.end\s*$", extracted.strip() + "\n.end\n", bench)
    Path("TB_LATCH_SR_post.spice").write_text(bench)

model = statement(bench, "xdut")[-1]
subcircuits = "\n".join(re.findall(r"(?ims)^\.subckt .*?^\.ends[^\n]*", bench))
conditions = "\n".join(line for line in bench.splitlines()
                       if line.lower().startswith((".lib ", ".temp ", ".options ")))
ground_supply = "VP VDD 0 1.8"
dc = ["Latch SR - puntos de operacion con entradas fijas", conditions, ground_supply]
for case, s, r in [("off", 0, 0), ("set", 1.8, 0), ("reset", 0, 1.8), ("forbid", 1.8, 1.8)]:
    dc.extend([f"VS_{case} s_{case} 0 {s}", f"VR_{case} r_{case} 0 {r}",
               f"XD_{case} s_{case} r_{case} q_{case} qb_{case} VDD 0 {model}"])
outputs = " ".join(f"v({node}_{case})" for case in ("off", "set", "reset", "forbid")
                   for node in ("q", "qb"))
dc.extend([subcircuits, ".control", "set wr_vecnames", "set wr_singlescale", "op",
           f"print {outputs}", f"wrdata dc.tsv {outputs}", ".endc", ".end"])
Path(f"DC_{mode}.spice").write_text("\n".join(dc) + "\n")
