"""Selecciona los modelos TT usados por los MOS 1.8 V del JK."""
import hashlib
from pathlib import Path
import re
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"referencias"))
from bench_dff import MODELS

MAIN = Path(MODELS)
DEVICES = {"nfet_01v8","pfet_01v8"}


def build(root):
    refs=root/"referencias"
    tech=MAIN.parent
    corner=tech/"corners"/"tt.spice"
    common=tech/"all.spice"
    tt_text=re.search(r"(?ims)^\.lib\s+tt\s*$\s*(.*?)^\.endl\s+tt\s*$",MAIN.read_text())[1]
    lines=[line for line in tt_text.splitlines() if line.startswith(".param mc_")]
    assert lines==[".param mc_mm_switch=0",".param mc_pr_switch=0"]
    includes=set()
    for rel in re.findall(r'(?im)^\.include\s+"([^"]+)"',corner.read_text()):
        if any(f"__{name}__" in rel for name in DEVICES):
            path=(corner.parent/rel).resolve()
            lines.append(f'.include "{path}"')
            includes.add(path)
    assert len(includes)==4
    common_text=common.read_text().split("* include all individual diode models")[0]
    assert ".option scale=1.0u" in common_text
    for rel in re.findall(r'(?im)^\.include\s+"([^"]+)"',common_text):
        path=(common.parent/rel).resolve()
        common_text=common_text.replace(f'"{rel}"',f'"{path}"')
        includes.add(path)
    lines.append(common_text.rstrip())
    for path in tuple(includes):
        for rel in re.findall(r'(?im)^\.include\s+"([^"]+)"',path.read_text()):
            nested=(path.parent/rel).resolve()
            assert not re.search(r'(?im)^\.include',nested.read_text())
            includes.add(nested)
    sources={MAIN,corner,common,*includes}
    manifest="".join(f"{hashlib.sha256(path.read_bytes()).hexdigest()}  {path}\n"
                     for path in sorted(sources))
    (refs/"SHA256_MODELOS_TT_JK.txt").write_text(manifest)
    (refs/"sky130_tt_jk.inc").write_text("* Subconjunto TT del PDK para nfet_01v8 y pfet_01v8\n"
                                         +"\n".join(lines)+"\n")
    print(len(sources),"archivos TT de procedencia comprobada")


if __name__=="__main__":
    build(Path(sys.argv[1]))
