"""Fuentes y vocabulario compartidos entre el visor y los índices."""
import json
import os
from pathlib import Path
import re

VISOR = Path(__file__).resolve().parent
ROOT = Path(os.environ.get("SKY130_ROOT", VISOR.parent)).resolve()
DOCS = ROOT / "04_Documentacion"
ESTADO = DOCS / "ESTADO_PROYECTO.md"
PDF = DOCS / "REQUISITOS_PDF.md"
CATEGORIAS = (
    ("Compuertas lógicas CMOS", "Compuertas_logicas_CMOS", range(1, 8)),
    ("Circuitos combinacionales", "Circuitos_combinacionales", range(8, 17)),
    ("Circuitos secuenciales", "Circuitos_secuenciales", range(17, 21)),
    ("Circuitos analógicos CMOS", "Circuitos_analogicos_CMOS", range(27, 34)),
)
RUBROS = {
    "esquema": "Esquemático Xschem", "simbolo": "Símbolo Xschem",
    "banco": "Banco Xschem de la revisión", "banco_antecedente": "Bancos Xschem históricos",
    "bancos_pre": "Bancos SPICE pre-layout", "bancos_post": "Bancos SPICE post-layout",
    "dependencias": "Dependencias del diseño y de los bancos",
    "pre": "Resultados pre-layout", "post": "Resultados post-layout",
    "comparativa": "Gráficas comparativas pre/post", "medidas": "Mediciones y tablas",
    "vista": "Vistas exportadas del esquemático", "layout": "Layout Magic",
    "drc": "DRC", "extraido": "Extracción de dispositivos para LVS",
    "parasitos_c": "Extracción capacitiva C", "parasitos_rc": "Extracción distribuida RC",
    "registros_extraccion": "Configuración y cotejos de extracción", "lvs": "LVS",
    "gds": "GDSII", "klayout": "Inspección KLayout", "informe": "Informe técnico",
    "matriz": "Matriz de cumplimiento", "manifiesto": "Manifiesto SHA-256",
    "script": "Scripts", "procedencia": "Procedencia y configuración",
    "similitud": "Cotejo de la reproducción", "config": "Configuración Xschem",
    "capas": "Capas KLayout", "complementos": "Limitaciones e incidencias documentadas",
    "caracterizacion": "Caracterizaciones complementarias",
}
PARASITOS = ("parasitos_c", "parasitos_rc", "registros_extraccion")
ROLES = {
    "definitiva": "Entrega definitiva",
    "didactica": "Variante didáctica",
    "subcelda": "Subcelda de la entrega",
    "historica": "Antecedente histórico",
}
ANALISIS = {
    "dc": "Punto de operación y datos DC",
    "ac": "Respuesta AC",
    "tran": "Ondas y datos transitorios",
    "verdad": "Tablas de verdad y comprobación lógica",
    "temporal": "Mediciones temporales",
    "pvt": "Proceso, tensión, temperatura y carga",
    "complementario": "Otros resultados y registros",
}
EVIDENCIA = (
    ("Xschem", ("esquema", "simbolo", "banco", "vista", "dependencias")),
    ("Ngspice pre-layout", ("pre", "bancos_pre")),
    ("Layout Magic", ("layout",)),
    ("DRC", ("drc",)),
    ("Extracción", ("extraido", *PARASITOS)),
    ("Ngspice post-layout", ("post", "bancos_post")),
    ("LVS Netgen", ("lvs",)),
    ("GDSII e inspección KLayout", ("gds", "klayout")),
)
OPCIONALES = {
    "config", "capas", "similitud", "vista", "procedencia", "banco_antecedente",
    "dependencias", "complementos", "caracterizacion", "comparativa", "medidas",
    *PARASITOS,
}
FILAS_ESTADO = re.compile(
    r"^\| (\d+) \| (.*?) \| (COMPLETA|PARCIAL|PENDIENTE) \| (.*?) \|$", re.M
)


def read_catalog():
    catalog = json.loads((ROOT / "06_Visor_Circuitos/catalogo.json").read_text(encoding="utf-8"))
    matrix = ESTADO.read_text(encoding="utf-8").split("## Matriz de actividades oficiales", 1)
    if len(matrix) != 2:
        raise ValueError(f"No se encontró la matriz de actividades en {ESTADO}")
    rows = FILAS_ESTADO.findall(matrix[1].split("\n## ", 1)[0])
    status = {int(n): (name, state, note) for n, name, state, note in rows}
    official = {n for _, _, group in CATEGORIAS for n in group}
    numbers = [activity["numero"] for activity in catalog["actividades"]]
    if set(numbers) != official or set(status) != official or len(rows) != len(numbers) or len(numbers) != len(official):
        raise ValueError("El catálogo, el estado canónico o la numeración oficial requieren revisión.")
    for activity in catalog["actividades"]:
        name, state, note = status[activity["numero"]]
        activity.update(nombre=name, estado=state, nota_estado=note)
        variants = activity["variantes"]
        roles = [v["rol"] for v in variants]
        if variants and (roles.count("definitiva") != 1 or any(role not in ROLES for role in roles)):
            raise ValueError(f"La actividad {activity['numero']} requiere una entrega definitiva y roles válidos.")
        activity["antecedentes"] = [
            v for v in catalog["accesos_previos"] if v.get("actividad_relacionada") == activity["numero"]
        ]
    def resolve_routes(item):
        if isinstance(item, dict):
            for key,value in item.items():
                if key in ("ruta","carpeta","resultados","respaldo"):
                    item[key] = resolve(value)
                elif key=="antecedentes":
                    continue
                elif key in ("fuentes", "fichas"):
                    item[key] = [resolve(p) for p in value]
                else:
                    resolve_routes(value)
        elif isinstance(item, list):
            for value in item:
                resolve_routes(value)

    def resolve(raw):
        p = Path(raw)
        dest = (ROOT/p).resolve()
        if p.is_absolute() or ROOT not in dest.parents:
            raise ValueError(f"Ruta de catálogo fuera de la entrega: {raw}")
        return str(dest)

    resolve_routes(catalog)
    return catalog


def activity_title(activity):
    return f"{activity['numero']:02d} · {activity['nombre']} [{activity['estado']}]"
