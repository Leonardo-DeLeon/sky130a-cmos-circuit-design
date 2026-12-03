#!/usr/bin/env python3
"""Abre un banco definitivo en Xschem y conserva cada simulación en una carpeta propia."""
import argparse
from datetime import datetime, timezone
from hashlib import sha256
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile

sys.dont_write_bytecode = True
from ejecucion import esquema_copia
from proyecto import ROOT

SETUP = ROOT / "07_Entorno"
BANKS = SETUP / "bancos_interactivos.json"
TYPES = {"Transient Analysis": "tran", "DC transfer characteristic": "dc",
         "AC Analysis": "ac", "Operating Point": "op"}


def command(env, name):
    path = env.get("SKY130_" + name.upper()) or (
        "/usr/local/bin/" + name if Path("/usr/local/bin", name).is_file() else shutil.which(name)
    )
    if not path:
        raise FileNotFoundError(f"Ejecutable no disponible: {name}")
    return path


def open_schematic(source, env):
    env = dict(env, PDK="sky130A")
    env.setdefault("PDK_ROOT", "/usr/local/share/pdk")
    env.pop("XSCHEM_USER_LIBRARY_PATH", None)
    with tempfile.TemporaryDirectory(prefix="sky130_xschem_") as tmp:
        work = Path(tmp)
        copied, env = esquema_copia(source, work, env)
        no_sim = (
            'proc simulate_from_button {args} {puts stderr {Abre un banco desde la opción 2 para simular.}};'
            'proc simulate {args} {simulate_from_button}'
        )
        cmd = [command(env, "xschem"), "--rcfile", str(SETUP / "xschemrc"),
               "--tcl", no_sim, "-o", str(work), str(copied)]
        subprocess.run(cmd, cwd=work, env=env, check=True)


def open_bank(source, env, runs=None, gui_script=None):
    source = Path(source).resolve(strict=True)
    item = str(source.relative_to(ROOT))
    bank = json.loads(BANKS.read_text())[item]
    env = dict(env, PDK="sky130A", SKY130_PYTHON=sys.executable, SKY130_GUI=__file__)
    env.setdefault("PDK_ROOT", "/usr/local/share/pdk")
    for key in ("PYTHONPATH", "PYTHONHOME", "XSCHEM_USER_LIBRARY_PATH"):
        env.pop(key, None)
    runs = Path(runs or env.get("SKY130_RUNS") or ROOT / "02_Simulaciones/Corridas").resolve()
    runs.mkdir(parents=True, exist_ok=True)
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    session = Path(tempfile.mkdtemp(prefix=f"{stamp}_Xschem_{bank['number']:02d}_{source.stem}_", dir=runs))
    print(f"Sesión Xschem · {session}", flush=True)
    copied, env = esquema_copia(source, session, env)
    (session / "banco.json").write_text(json.dumps(dict(bank, source=item,
        input_sha256=sha256(source.read_bytes()).hexdigest(),
        session_schematic_sha256=sha256(copied.read_bytes()).hexdigest()), ensure_ascii=False, indent=2))
    env["SKY130_SESSION"] = str(session)
    cmd = [command(env, "xschem"), "--rcfile", str(SETUP / "xschemrc"),
           "--command", "source [file join [file dirname [file dirname $env(SKY130_GUI)]] 07_Entorno interactivo.tcl]",
           "-o", str(session)]
    if gui_script:
        env["SKY130_GUI_CHECK"] = str(Path(gui_script).resolve(strict=True))
    (session / "xschem_comando.json").write_text(json.dumps(cmd + [str(copied)], indent=2))
    with (session / "xschem.log").open("w") as log:
        result = subprocess.run(cmd + [str(copied)], cwd=session, env=env, stdout=log, stderr=subprocess.STDOUT)
    (session / "xschem_exit.txt").write_text(str(result.returncode) + "\n")
    if result.returncode:
        raise RuntimeError(f"Xschem terminó con código {result.returncode}. Consulta {session / 'xschem.log'}")
    return session


def raw_header(path):
    with path.open("rb") as stream:
        length = path.stat().st_size
        while stream.tell() < length:
            header = {}
            vectors = []
            reading_names = False
            while True:
                line = stream.readline(8192).decode("ascii", "replace").strip()
                if line == "Binary:":
                    break
                if not line:
                    if stream.tell() == length:
                        raise ValueError(f"RAW incompleto: {path}")
                    continue
                if line == "Variables:":
                    reading_names = True
                elif reading_names:
                    vectors.append(line.split()[1].lower())
                elif ":" in line:
                    key, value = line.split(":", 1)
                    header[key] = value.strip()
            count, points = int(header["No. Variables"]), int(header["No. Points"])
            flags = header["Flags"].split()
            size = 8 * count * points * (2 if "complex" in flags else 1)
            if count != len(vectors) or points <= 0 or stream.tell() + size > length:
                raise ValueError(f"Datos RAW incompletos: {path}")
            yield {"type": TYPES.get(header["Plotname"], header["Plotname"]), "points": points, "vectors": vectors}
            stream.seek(size, os.SEEK_CUR)


def simulate(netlist, env):
    netlist = Path(netlist).resolve(strict=True)
    session = Path(env["SKY130_SESSION"])
    bank = json.loads((session / "banco.json").read_text())
    if netlist.parent != session or netlist.stem != Path(bank["source"]).stem:
        raise ValueError("El netlist debe corresponder al banco que abrió esta sesión.")
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S.%fZ")
    attempt = Path(tempfile.mkdtemp(prefix=stamp + "_ngspice_", dir=session))
    latest = session / "latest"
    if latest.is_symlink():
        latest.unlink()
    frozen = attempt / netlist.name
    shutil.copy2(netlist, frozen)
    text = frozen.read_text(errors="replace")
    blocks = re.findall(r"(?ims)^\.control\b(.*?)^\.endc\b", text)
    if bool(blocks) != bank["control"] or re.search(
        r"(?im)^\s*(?:shell|source|exec|cd|load|hardcopy)\b", "\n".join(blocks)
    ):
        raise ValueError("El netlist presenta comandos de control fuera del banco interactivo.")
    for target in re.findall(r"(?im)^[ \t]*(?:write|wrdata)\s+(\S+)", "\n".join(blocks)):
        relative = Path(target)
        if (not re.fullmatch(r"[\w./-]+", target) or relative.is_absolute() or ".." in relative.parts):
            raise ValueError(f"Salida incompatible con la carpeta de corrida: {target}")
        (attempt / relative.parent).mkdir(parents=True, exist_ok=True)
    cmd = [command(env, "ngspice"), "-n", "-b", "-o", "ngspice.log"]
    if not blocks:
        cmd += ["-r", netlist.stem + ".raw"]
    cmd.append(frozen.name)
    with (attempt / "comando.json").open("w") as trace:
        json.dump({"argv": cmd, "cwd": str(attempt), "PDK_ROOT": env["PDK_ROOT"], "PDK": env["PDK"],
                   "netlist_sha256": sha256(frozen.read_bytes()).hexdigest()}, trace, indent=2)
    env = dict(env, SPICE_USERINIT_DIR=str(attempt), SPICE_ASCIIRAWFILE="0")
    with (attempt / "ngspice_terminal.log").open("w") as log:
        result = subprocess.run(cmd, cwd=attempt, env=env, stdout=log, stderr=subprocess.STDOUT)
    (attempt / "ngspice_exit.txt").write_text(str(result.returncode) + "\n")
    ng_log = (attempt / "ngspice.log").read_text(errors="replace")
    if result.returncode or re.search(r"(?im)^\s*(?:fatal error|error\b|pperror:)|simulation\(s\) aborted", ng_log):
        raise RuntimeError(f"Corrida de Ngspice fallida. Consulta {attempt / 'ngspice.log'}")
    raw_plots = {name: list(raw_header(attempt / name)) for name in
                 sorted({graph["raw"] for graph in bank["groups"]})}
    for graph in bank["groups"]:
        vectors = {wave[2] for wave in graph["waves"]}
        candidates = [plot for plot in raw_plots[graph["raw"]] if plot["type"] == graph["analysis"]]
        if not candidates or any(vectors.difference(plot["vectors"]) for plot in candidates):
            raise ValueError(f"El RAW {attempt / graph['raw']} no contiene {graph['analysis']} con {sorted(vectors)}")
    (attempt / "raw_validado.json").write_text(json.dumps(raw_plots, indent=2) + "\n")
    latest.symlink_to(attempt.name, target_is_directory=True)
    print(f"Ngspice terminó correctamente. Ondas nuevas en {attempt}", flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--abrir", type=Path)
    mode.add_argument("--consultar", type=Path)
    mode.add_argument("--simulate", type=Path, help=argparse.SUPPRESS)
    parser.add_argument("--corridas", type=Path)
    parser.add_argument("--prueba-gui", type=Path, help=argparse.SUPPRESS)
    args = parser.parse_args()
    try:
        if args.abrir:
            open_bank(args.abrir, os.environ, args.corridas, args.prueba_gui)
        elif args.consultar:
            open_schematic(args.consultar, os.environ)
        else:
            simulate(args.simulate, os.environ)
    except (OSError, ValueError, KeyError, RuntimeError, subprocess.CalledProcessError) as error:
        parser.exit(1, f"{error}\n")


if __name__ == "__main__":
    main()
