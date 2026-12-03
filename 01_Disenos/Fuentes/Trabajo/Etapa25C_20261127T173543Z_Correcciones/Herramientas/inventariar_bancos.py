"""Lee la interfaz y las inclusiones declaradas de los bancos catalogados."""
import csv
from pathlib import Path
import re
import sys

unit = Path(__file__).resolve().parents[1]
root = unit.parents[2]
sys.path.insert(0, str(root/"06_Visor_Circuitos"))
from proyecto import read_catalog

include = re.compile(r'^\s*\.(include|inc|lib)\s+(?:"([^"]+)"|\x27([^\x27]+)\x27|(\S+))', re.I | re.M)
component = re.compile(r'^C \{([^{}]+)\}', re.M)
pdk = Path("/usr/local/share/pdk/sky130A")
xschem_lib = Path("/usr/local/share/xschem/xschem_library")
catalog = read_catalog()
inventory = []
details = []
for act in catalog["actividades"]:
    for v in act["variantes"]:
        groups = v["archivos"]
        scheme = Path(groups["esquema"][0]["ruta"]).stem.casefold()
        counts = []
        for group in ("banco", "banco_antecedente", "bancos_pre", "bancos_post"):
            banks = groups.get(group, [])
            counts.append(len(banks))
            for obj in banks:
                f = Path(obj["ruta"])
                contents = f.read_text(errors="replace")
                found = []
                missing = []
                if f.suffix == ".sch":
                    for sym in component.findall(contents):
                        symbol = Path(sym)
                        roots = (f.parent, Path(v["carpeta"])/"diseno",
                                 pdk/"libs.tech/xschem", xschem_lib, xschem_lib/"devices", Path.home()/".xschem/xschem_library")
                        if any((base/symbol).is_file() for base in roots):
                            found.append(symbol.name)
                        else:
                            missing.append(sym)
                    stimulus = "componentes Xschem"
                else:
                    for mode, *paths in include.findall(contents):
                        target = Path(next(p for p in paths if p))
                        if mode.lower() == "lib" and len(target.parts) == 1 and not target.suffix:
                            continue
                        if (f.parent/target).is_file() or (Path(v["resultados"])/target).is_file():
                            found.append(str(target))
                        else:
                            missing.append(str(target))
                    stimulus = ", ".join(sorted(set(re.findall(
                        r"(?im)^\s*\.?(op|dc|ac|tran|run)\b", contents.lower()))))
                details.append((act["numero"], v["revision"], v["rol"], group, str(f), stimulus,
                                " | ".join(dict.fromkeys(found)), " | ".join(dict.fromkeys(missing))))
        inventory.append((act["numero"], v["revision"], v["rol"], scheme, *counts))
files = (
    ("INVENTARIO_BANCOS", ("actividad", "revision", "rol", "top_esquema", "bancos_xschem",
                           "antecedentes_xschem", "bancos_spice_pre", "bancos_spice_post"), inventory),
    ("REFERENCIAS_BANCOS", ("actividad", "revision", "rol", "grupo", "ruta", "analisis_declarado",
                            "referencias_visibles", "referencias_a_resolver_segun_configuracion"), details),
)
for name, header, rows in files:
    with (unit/"Registros"/f"{name}.csv").open("w") as f:
        csv.writer(f).writerows([header,*rows])
print(f"{len(inventory)} variantes, {len(details)} bancos consultables.")
for row in inventory:
    if row[2]=="definitiva":
        assert row[4] > 0 and row[6] > 0 and row[7] > 0, row
