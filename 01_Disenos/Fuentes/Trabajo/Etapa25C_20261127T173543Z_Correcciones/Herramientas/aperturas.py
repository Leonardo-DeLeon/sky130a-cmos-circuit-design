"""Prueba ventanas de consulta del visor sin ejecutar bancos."""
import importlib.util
import os
from pathlib import Path, PureWindowsPath
import subprocess
import sys
import tempfile

sys.dont_write_bytecode = True
unit = Path(__file__).resolve().parents[1]
root = unit.parents[2]
helper = root / "04_Documentacion/pruebas/20261126_centralizacion/probar_aperturas.py"
spec = importlib.util.spec_from_file_location("ventanas", helper)
windows = importlib.util.module_from_spec(spec)
spec.loader.exec_module(windows)
viewer = windows.m


def variant(number):
    return next(v for a in windows.catalog["actividades"] if a["numero"] == number
                for v in a["variantes"] if v["rol"] == "definitiva")


def first(v, key, suffix=None):
    return next(i for i in viewer.items(v, key)
                if suffix is None or Path(i["ruta"]).suffix == suffix)


def desktop(item):
    path = viewer.path_of(item)
    with tempfile.TemporaryDirectory(prefix="circuitos_prueba_edge_") as profile:
        uri = PureWindowsPath(viewer.win_path(path)).as_uri()
        command = [viewer.EDGE, f"--user-data-dir={viewer.win_path(Path(profile))}",
                   "--inprivate", "--no-first-run", "--disable-background-networking",
                   "--new-window", uri]
        windows.gui_run(lambda: viewer.run(command, cwd=viewer.EDGE.parent), path.name, True)


nor = variant(3)
jk = variant(19)
opamp = variant(32)
tests = [
    ("Xschem · banco Etapa 25B", lambda: windows.gui_run(
        lambda: viewer.open_xschem(first(nor, "banco"), nor), "TB_NOR2_COMPACT")),
    ("Xschem · operacional definitivo", lambda: windows.gui_run(
        lambda: viewer.open_xschem(first(opamp, "esquema"), opamp), "OPAMP_2STAGE")),
    ("Magic · layout JK", lambda: windows.gui_run(
        lambda: viewer.open_magic(first(jk, "layout")), "JK_FF")),
    ("KLayout · GDSII NOR2", lambda: windows.gui_run(
        lambda: viewer.open_klayout(first(nor, "gds"), nor), "NOR2_COMPACT", True)),
    ("SVG · comparación JK", lambda: desktop(first(jk, "comparativa", ".svg"))),
    ("PNG · inspección JK", lambda: desktop(first(jk, "klayout", ".png"))),
]
passed = 0
for name, launch in tests:
    print(f"\n{name}", flush=True)
    try:
        launch()
    except (OSError, RuntimeError, subprocess.SubprocessError) as exc:
        print(f"FALLO {type(exc).__name__}: {exc}", flush=True)
    else:
        passed += 1
print(f"Aperturas confirmadas {passed}/{len(tests)}.")
sys.exit(passed != len(tests))
