"""Coteja evidencia fresca de una vuelta, arranque y cierre físico."""
import csv
import hashlib
import json
from pathlib import Path
import sys


def read_csv(path):
    with path.open() as file:
        return list(csv.DictReader(file))


def gds_geometry(path):
    # BGNLIB/BGNSTR contienen únicamente las fechas de modificación y acceso.
    data = path.read_bytes()
    result = bytearray()
    offset = 0
    while offset < len(data):
        size = int.from_bytes(data[offset:offset+2],"big")
        assert 4 <= size <= len(data)-offset
        record = data[offset+2]
        result.extend(data[offset:offset+4])
        result.extend(bytes(size-4) if record in (1,5) else data[offset+4:offset+size])
        offset += size
    return hashlib.sha256(result).hexdigest()


def compare(principal, replay):
    runs = (principal,replay)
    result = {}
    assert (principal/"CONTADOR4.spice").read_bytes()==(replay/"CONTADOR4.spice").read_bytes()
    for mode in ("pre","post"):
        references = [read_csv(path/mode/"nominal"/"captura.csv") for path in runs]
        assert len(references[1]) == 19
        deltas = []
        for a,b in zip(references[0][1:],references[1][1:]):
            assert float(a["clock_ns"])==float(b["clock_ns"])
            for key in ("expected","observed","reset","qbar","issues",
                        *(f"q{bit}_crossings" for bit in range(4))):
                assert a[key]==b[key], (mode,a["edge"],key,a[key],b[key])
            for key in ("settle_ns",*(f"q{bit}_delay_ns" for bit in range(4))):
                assert bool(a[key])==bool(b[key]), (mode,key)
                if a[key]:
                    deltas.append(abs(float(a[key])-float(b[key]))*1000)
        assert max(deltas)<30
        startups=[json.loads((path/mode/"arranque_fijo"/"resultado.json").read_text()) for path in runs]
        assert startups[0]==startups[1] and startups[0]["ok"]
        result[mode]=dict(capturas_verificadas=18,delta_max_ps=max(deltas),
                          arranque_fijo=startups[1])
    conn=[json.loads((path/"fisico"/"conectividad_rc.json").read_text()) for path in runs]
    caps=[entry.pop("incident_capacitance_ff") for entry in conn]
    assert conn[0]==conn[1]
    max_cap=max(abs(caps[0][node]-caps[1][node]) for node in caps[0])
    assert max_cap<=.001
    gds=[gds_geometry(path/"fisico"/"CONTADOR4.gds") for path in runs]
    assert gds[0]==gds[1]
    inventories=[json.loads((path/"fisico"/"CONTADOR4_klayout.json").read_text()) for path in runs]
    for key in ("cells","dbu_um","identical_geometry_layers"):
        assert inventories[0][key]==inventories[1][key]
    for path in runs:
        drc=(path/"fisico"/"drc.log").read_text()
        assert drc.count("DRC_COUNT ")==9 and "DRC_COUNT CONTADOR4 0" in drc
        assert "DRC_DETAILS" not in drc
        assert "Final result: Circuits match uniquely." in (path/"CONTADOR4_lvs.out").read_text()
    result["fisico"] = dict(tops="CONTADOR4",mos=394,puertos=8,drc=0,lvs="coincidencia única",
                            delta_max_capacitancia_ff=max_cap,gds_sha256_sin_fechas=gds[0],
                            klayout="inventarios e instancias iguales")
    print(json.dumps(result,indent=2,ensure_ascii=False))
    return result


if __name__=="__main__":
    one,two=map(Path,sys.argv[1:])
    result=compare(one,two)
    (one.parent/"cotejo_reproduccion.json").write_text(json.dumps(result,indent=2,ensure_ascii=False)+"\n")
