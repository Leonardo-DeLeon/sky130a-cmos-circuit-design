"""Registra los archivos de modelo seleccionados para la esquina TT."""
from pathlib import Path
import hashlib
import re
import sys

from bench import MODELS

main = Path(MODELS)
text = main.read_text()
tt = re.search(r"(?ims)^\.lib\s+tt\s*$\s*(.*?)^\.endl\s+tt\s*$",text)
assert tt
paths = {main}


def includes(parent, body):
    for name in re.findall(r'(?im)^\s*\.inc(?:lude)?\s+["\']?([^"\'\s]+)',body):
        model=(parent.parent/name).resolve()
        if model not in paths:
            paths.add(model)
            includes(model,model.read_text())


includes(main,tt[1])
out=Path(sys.argv[1])
out.write_text("".join(f"{hashlib.sha256(path.read_bytes()).hexdigest()}  {path}\n"
                       for path in sorted(paths)))
print(f"{len(paths)} archivos de modelos registrados")
