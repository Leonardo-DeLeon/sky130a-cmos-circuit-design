"""Valida rutas de menú, fases, aperturas de datos y cancelación."""
import csv
import io
from importlib.machinery import SourceFileLoader
from importlib.util import module_from_spec, spec_from_loader
import os
from pathlib import Path
import re
import shutil
import struct
import subprocess
import sys
import xml.etree.ElementTree as ET

sys.dont_write_bytecode = True
unit = Path(__file__).resolve().parents[1]
root = unit.parents[2]
viewer = root / "06_Visor_Circuitos"
register = unit / "Registros"
sys.path.insert(0, str(viewer))
spec = spec_from_loader("visor", SourceFileLoader("visor", str(viewer / "circuitos")))
m = module_from_spec(spec)
spec.loader.exec_module(m)
catalog = m.read_catalog()
variants = {a["numero"]: next(v for v in a["variantes"] if v["rol"] == "definitiva")
            for a in catalog["actividades"]}
command = shutil.which("circuitos")
assert Path(command).resolve() == viewer / "circuitos"

def navigation(log, options, *expected, absent=(), exe=(command,)):
    result = subprocess.run(exe, input="".join(f"{n}\n" for n in options), text=True,
                            stdout=subprocess.PIPE, stderr=subprocess.STDOUT, cwd="/tmp",
                            timeout=25, env=m.ENV)
    (register / (log + ".log")).write_text(result.stdout)
    print(log, result.returncode, expected, flush=True)
    assert result.returncode == 0, log
    for error in ("Opción inválida.", "No se pudo completar la consulta", "Traceback"):
        assert error not in result.stdout, (log, error)
    for term in expected:
        assert term in result.stdout, (log, term)
    for term in absent:
        assert term not in result.stdout, (log, term)
    return result.stdout

summary = []
for category, (_, _, numbers) in enumerate(m.CATEGORIAS, 1):
    for n in numbers:
        a = next(a for a in catalog["actividades"] if a["numero"] == n)
        v = variants[n]
        output = navigation(f"navegacion_{n:02d}", (category, n, 13, 0, 0, 0, 0),
                            m.activity_title(a), v["revision"], "Entrega definitiva",
                            *(f"{i:>3}) {title}" for i, (title, _) in enumerate(m.EVIDENCIA, 1)),
                            absent=("sin archivo disponible",))
        summary.append((category, n, a["nombre"], v["revision"], "8/8", "PASS"))
with (register / "NAVEGACION_27.csv").open("w") as f:
    csv.writer(f).writerows([("categoria", "actividad", "nombre", "revision", "pasos_con_archivos", "resultado"), *summary])

navigation("pre_25b_raw", (1, 3, 3, 3, 1, 0, 0, 0, 0, 0), "Loading raw data file", "17104 long", "v(z)",
           absent=("=== Post-layout ===", "Gráficas comparativas pre/post"))
navigation("post_guardado", (1, 3, 4, 3, 0, 0, 0, 0), "NOR2_waveforms.txt",
           absent=("=== Pre-layout ===", "Gráficas comparativas pre/post", "Etapa25B_20261127T164725Z_Correcciones/Corridas"))

navigation("extraccion_capacitiva", (1, 3, 10, 1, 0, 0, 0, 0), "NOR2_POST.spice", "Extracción capacitiva C",
           absent=("2) Extracción distribuida RC",))
navigation("extraccion_rc", (4, 31, 10, 2, 1, 0, 0, 0, 0, 0), "CURRENT_SOURCE_RC.spice", "2) Extracción distribuida RC",
           absent=("1) Extracción capacitiva C",))
navigation("espejo_recuperado", (4, 30, 12, 0, 0, 0), "Work 2026-11-23 recuperado",
           "MATRIZ_ESPEJO_CORRIENTE.md", "Espejo NMOS 1:1")
navigation("opamp_variantes", (4, 32, 20, 1, 0, 0, 0, 0, 0), "Entrega definitiva · Operacional CMOS de dos etapas",
           "Variante didáctica · Operacional de una etapa")
navigation("ring5_informe", (4, 33, 11, 1, 0, 0, 0, 0), "RING5", "INFORME.md", "clasificación B")
navigation("matriz_proyecto", (6, 9, 1, 0, 0, 0), "MATRIZ_CUMPLIMIENTO_ACTUALIZADA.csv", "CUMPLE CON OBSERVACIONES")
navigation("hallazgos_proyecto", (6, 9, 2, 0, 0, 0), "CIERRE_HALLAZGOS.csv", "H-25A-01")
navigation("banco_25b", (1, 3, 18, 2, 6, 0, 0, 0, 0, 0), "TB_NOR2_COMPACT.spice", "Etapa 25B")

# Audita llamadas a procesos en la ruta real de cancelación, que debe
# regresar al menú de actividad sin iniciar un ejecutor ni crear carpetas.
before = {p.name for p in Path(variants[33]["carpeta"]).iterdir()}
old_input, old_argv = sys.stdin, sys.argv
try:
    sys.argv = [str(viewer / "circuitos")]
    sys.stdin = io.StringIO("4\n33\n15\n1\nCANCELAR\n0\n0\n0\n")
    fd = os.dup(1)
    log = register / "reproduccion_cancelada.log"
    sys.stdout.flush()
    with log.open("w") as target:
        os.dup2(target.fileno(), 1)
        events = []
        def watch(event, args):
            if event == "subprocess.Popen":
                events.append(args[0])
        sys.addaudithook(watch)
        try:
            result = m.main()
        finally:
            sys.stdout.flush()
            os.dup2(fd, 1)
            os.close(fd)
    assert result == 0 and not events and before == {p.name for p in Path(variants[33]["carpeta"]).iterdir()}
finally:
    sys.stdin, sys.argv = old_input, old_argv
assert "Reproducción cancelada." in log.read_text()
with log.open("a") as f:
    f.write("\nSubprocesos: 0. Corridas nuevas: 0.\n")

for n, v in variants.items():
    for phase in ("pre", "post"):
        selected = []
        old = m.grouped_actions
        m.grouped_actions = lambda title, groups: selected.extend(item for _, files, _ in groups for item in files)
        try:
            m.wave_menu(v, phase)
        finally:
            m.grouped_actions = old
        expected = {i["ruta"] for i in m.items(v, phase, f"bancos_{phase}")}
        seen = {i["ruta"] for i in selected}
        assert seen == expected, (n, phase, seen ^ expected)
        other = "post" if phase == "pre" else "pre"
        assert not (seen & {i["ruta"] for i in m.items(v, other, f"bancos_{other}", "comparativa")}), (n, phase)
print("54 menús por fase comprobados, sin archivos de la otra fase ni de comparativas.")

from graficas import generate_svg
d = unit / "Evidencias/07/25B/comprobacion_transitoria.csv"
with d.open() as f:
    table = list(csv.DictReader(f))
assert len(table) == 11 and all(r["resultado"] == "PASS" for r in table), table[0]
choices = iter((2, 6))
result = generate_svg(d, lambda *_: next(choices))
svg = ET.parse(result)
assert len(list(svg.iter())) >= 20
shutil.copyfile(result, register / "grafica_csv.svg")
result.unlink()
screens = list((unit / "Evidencias/19/consulta/klayout").glob("*.png"))
with screens[0].open("rb") as f:
    header = f.read(24)
assert header[:8] == b"\x89PNG\r\n\x1a\n"
print("PNG", struct.unpack(">II", header[16:24]), "y SVG generado desde CSV comprobados.")
