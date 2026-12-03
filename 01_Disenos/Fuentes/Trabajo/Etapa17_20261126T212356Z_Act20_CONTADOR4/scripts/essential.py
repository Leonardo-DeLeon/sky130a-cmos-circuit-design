"""Repite una vuelta completa y el arranque sin imponer estado."""
from pathlib import Path
import sys

from evaluate import evaluate
from simulate import simulate
from stimulus import startup, timing


def essential(run, mode):
    for name,case in (("nominal",timing(13,13)),("arranque_fijo",startup(False,0))):
        folder = simulate(run,mode,name,case,details=name=="nominal")
        assert evaluate(folder)["ok"], folder


if __name__=="__main__":
    essential(Path(sys.argv[1]).resolve(),sys.argv[2])
