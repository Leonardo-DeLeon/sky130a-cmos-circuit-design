"""Coteja las corridas y admite exclusivamente fechas diferentes en GDSII."""
from pathlib import Path
import sys

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"scripts"))
from comparar import load, match, match_table, scalar_metrics
from medicion import csv_write


def records(path):
    data = path.read_bytes()
    offset = 0
    while offset < len(data):
        length = int.from_bytes(data[offset:offset+2],"big")
        assert length >= 4 and length % 2 == 0 and offset+length <= len(data)
        yield data[offset:offset+length]
        offset += length


primary,repeated,output = map(Path,sys.argv[1:])
rows = []
for mode in ("pre","post"):
    a,b = primary/mode,repeated/mode
    first,second = [dict(scalar_metrics(load(folder/"medidas.json"))) for folder in (a,b)]
    assert first.keys()==second.keys()
    for k,v in first.items():
        assert match(v,second[k],k.split(".")[-1]), (mode,k,v,second[k])
    for path in sorted(a.glob("*.csv")):
        count,delta = match_table(path,b/path.name)
        rows.append(dict(modelo=mode,archivo=path.name,campos=count,max_diferencia_absoluta=delta))

fa,fb = (folder/"fisico" for folder in (primary,repeated))
rcon_a,rcon_b=[load(folder/"conectividad_rc.json") for folder in (fa,fb)]
for name in ("rc_sha256","rc_sim_sha256"):
    print(f"{name}: {rcon_a.pop(name)} / {rcon_b.pop(name)}")
assert rcon_a==rcon_b, (rcon_a,rcon_b)
ra,rb = [list(records(folder/"CURRENT_SOURCE.gds")) for folder in (fa,fb)]
assert len(ra)==len(rb)
differences=[]
for i,(a,b) in enumerate(zip(ra,rb)):
    if a!=b:
        assert len(a)==len(b)==28 and a[:4]==b[:4] and a[2] in (0x01,0x05) and a[3]==0x02
        differences.append(dict(indice=i,registro={1:"BGNLIB",5:"BGNSTR"}[a[2]]))
ka,kb=[load(folder/"klayout.json") for folder in (fa,fb)]
hash_a,hash_b=[data.pop("sha256_gds") for data in (ka,kb)]
assert ka==kb and bool(differences)==(hash_a!=hash_b)
for folder in (fa,fb):
    for path,top in (("magic.log","CURRENT_SOURCE"),("reimportado/magic.log","GDS_CURRENT_SOURCE")):
        assert f"DRC_COUNT {top} 0" in (folder/path).read_text().splitlines()
    for path in ("CURRENT_SOURCE_lvs.out","reimportado/CURRENT_SOURCE_gds_lvs.out"):
        report=(folder/path).read_text()
        assert "Final result: Circuits match uniquely." in report and "Cell pin lists are equivalent." in report
        assert "Property errors were found" not in report
csv_write(output,rows)
print(f"Campos cotejados: {sum(r['campos'] for r in rows)}")
print(f"Máxima diferencia numérica absoluta de las tablas: {max(r['max_diferencia_absoluta'] for r in rows):.9g}")
print("Métricas escalares, RC, geometría KLayout, DRC y LVS conformes.")
print(f"GDSII: {len(ra)} registros; diferencias de fechas: {differences}.")
print(f"SHA-256 de GDSII a cotejo: {hash_a} / {hash_b}")
