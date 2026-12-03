"""Enumera las dependencias de modelos usadas por TT, SS y FF."""
from pathlib import Path
import os
import re

tech = Path(os.environ["PDK_ROOT"], os.environ["PDK"],"libs.tech")
lib = tech/"ngspice/sky130.lib.spice"
seen = {lib}


def visit(path, data):
    for entry in re.findall(r'^\s*\.incl(?:ude)?\s+["\']?([^\s"\']+)', data, re.I | re.M):
        child = (path.parent/entry).resolve(strict=True)
        if child not in seen:
            seen.add(child)
            visit(child, child.read_text(errors="replace"))


for corner in ("tt","ss","ff"):
    section = re.search(rf"^\.lib {corner}\s*$([\s\S]+?)^\.endl\b",lib.read_text(),re.M)[1]
    visit(lib,section)
for rel in ("xschem/xschemrc","xschem/sky130_fd_pr/pfet_01v8.sym", "xschem/sky130_fd_pr/nfet_01v8.sym",
            "xschem/sky130_fd_pr/cap_mim_m3_1.sym","magic/sky130A.magicrc",
            "magic/sky130A.tech", "netgen/sky130A_setup.tcl","klayout/tech/sky130A.lyp"):
    seen.add(tech/rel)
for path in sorted(seen):
    print(path)
