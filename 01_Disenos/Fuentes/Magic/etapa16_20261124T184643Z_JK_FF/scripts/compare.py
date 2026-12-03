"""Genera comparaciones de medidas y coteja la reproducción independiente."""
from collections import Counter
import csv
import hashlib
import json
from pathlib import Path
import sys

from evaluate import csv_save


def table(path):
    with path.open(newline="") as source:
        return list(csv.DictReader(source))


def maxdiff(a,b,fields):
    data=[]
    for x,y in zip(a,b):
        for key in fields:
            if x[key] or y[key]:
                assert x[key] and y[key], (key,x,y)
                data.append(abs(float(x[key])-float(y[key])))
    return max(data,default=0.0)


def comparison(run):
    cycles = [table(run/mode/"captura.csv") for mode in ("pre","post")]
    rows = []
    for pre,post in zip(*cycles):
        assert pre["ciclo"]==post["ciclo"] and pre["q_esperado"]==post["q_esperado"]
        row = dict(ciclo=pre["ciclo"],j=pre["j"],k=pre["k"],q=pre["q_esperado"])
        for key in ("t_clk_q_ns","t_clk_qbar_ns","asentamiento_ns"):
            row.update({key+"_pre":pre[key],key+"_post":post[key],
                key+"_delta":float(post[key])-float(pre[key]) if pre[key] and post[key] else ""})
        rows.append(row)
    csv_save(run/"comparacion_flancos.csv",rows)
    limits = [table(run/mode/"limites.csv") for mode in ("pre","post")]
    rows = []
    for pre,post in zip(*limits):
        fields=("medida","pin","bit")
        assert tuple(pre[k] for k in fields)==tuple(post[k] for k in fields)
        row={k:pre[k] for k in fields}
        for key in ("fallo_ns","pasa_ns","monotono"):
            row.update({key+"_pre":pre[key],key+"_post":post[key]})
        row["diferencia_primer_pasa_ns"]=float(post["pasa_ns"])-float(pre["pasa_ns"])
        rows.append(row)
    csv_save(run/"comparacion_barridos.csv",rows)


def gds_geometry(path):
    data=path.read_bytes()
    blocks=[]
    position=0
    while position < len(data) and any(data[position:position+4]):
        length=int.from_bytes(data[position:position+2],"big")
        assert length>=4 and position+length<=len(data)
        block=data[position:position+length]
        if block[2] in (1,5):
            block=block[:4]+bytes(length-4)
        blocks.append(block)
        position+=length
    assert not any(data[position:])
    return hashlib.sha256(b"".join(blocks)).hexdigest()


def rc_netlist(run):
    mos, res, cap = Counter(), Counter(), {}
    path=run/"fisico"/"JK_FF_RC.spice"
    for line in path.read_text().lower().splitlines():
        if line.startswith("x"):
            mos[tuple(line.split()[1:])]+=1
        if line.startswith(("r","c")):
            name,a,b,value,*_ = line.split()
            nodes=tuple(sorted((a,b)))
            if name.startswith("r"):
                res[(nodes,float(value))]+=1
            else:
                ff=float(value[:-1]) if value.endswith("f") else float(value)*1e15
                cap[nodes]=cap.get(nodes,0)+ff
    return mos,res,cap


def verify(main,second):
    report={}
    for mode in ("pre","post"):
        a,b=(p/mode for p in (main,second))
        for name in ("captura.csv","arranque.csv","toggle_65ns.csv",
                     "fases.csv","realimentacion.csv","retardos_jk.csv"):
            assert (a/name).is_file() and (b/name).is_file(),name
        phases = table(a/"fases.csv"),table(b/"fases.csv")
        nominal = table(a/"captura.csv"),table(b/"captura.csv")
        routes = table(a/"retardos_jk.csv"),table(b/"retardos_jk.csv")
        toggles = table(a/"toggle_65ns.csv"),table(b/"toggle_65ns.csv")
        summary1=json.loads((a/"resultados.json").read_text())
        covered=summary1.pop("puntos_temporales")
        other=b/"resultados.json"
        full=other.is_file() and (b/"barridos.csv").is_file()
        summary2=json.loads((other if full else b/"resultados_functional.json").read_text())
        assert summary1=={k:v for k,v in summary2.items() if k!="puntos_temporales"}
        if full:
            timing=table(a/"barridos.csv"),table(b/"barridos.csv")
            assert len(timing[0])==len(timing[1])==covered
            fields=("kind","pin","target","offset_ns","pasa")
            difference=[tuple(x[k] for k in fields) for x,y in zip(*timing)
                        if any(x[k]!=y[k] for k in fields)]
            assert not difference,(mode,difference)
            assert (a/"limites.csv").read_bytes()==(b/"limites.csv").read_bytes()
            repeated=covered
        else:
            expected=set()
            for row in table(a/"limites.csv"):
                label=(row["medida"],row["pin"],int(row["bit"]))
                expected.add((*label,float(row["fallo_ns"]),"False"))
                expected.add((*label,float(row["pasa_ns"]),"True"))
            brackets=table(b/"limites_independientes.csv")
            observed={(row["kind"],row["pin"],int(row["target"]),float(row["offset_ns"]),row["pasa"])
                      for row in brackets}
            assert len(brackets)==len(expected)==24
            assert expected==observed,(expected-observed,observed-expected)
            repeated=len(brackets)
        d_nominal=maxdiff(nominal[0][1:],nominal[1][1:],("t_clk_q_ns","t_clk_qbar_ns","asentamiento_ns"))
        d_routes=maxdiff(*routes,("retardo_ns",))
        d_toggles=maxdiff(*toggles,("t_clk_q_ns","t_clk_qbar_ns","asentamiento_ns"))
        d_phase=maxdiff(*phases,("separacion_ns",))
        assert max(d_nominal,d_toggles,d_routes,d_phase)<.06,(mode,d_nominal,d_toggles,d_routes,d_phase)
        report[mode]=dict(puntos_principal=covered,puntos_repetidos=repeated,clasificaciones_iguales=True,
                         max_delta_nominal_ps=d_nominal*1e3,max_delta_rutas_ps=d_routes*1e3,
                         max_delta_toggle_ps=d_toggles*1e3,max_delta_fases_ps=d_phase*1e3)
    a,b=rc_netlist(main),rc_netlist(second)
    assert a[:2]==b[:2]
    assert a[2].keys()==b[2].keys()
    difference=max(abs(a[2][k]-b[2][k]) for k in a[2])
    assert difference < .00011,difference
    report["max_delta_rc_capacitancia_ff"]=difference
    names=("principal","independiente")
    gdsh=[]
    for run,label in zip((main,second),names):
        assert "Final result: Circuits match uniquely." in (run/"JK_FF_lvs.out").read_text()
        physical=run/"fisico"
        drc=[line for line in (physical/"drc.log").read_text().splitlines() if line.startswith("DRC_COUNT ")]
        assert len(drc)==8 and all(line.endswith(" 0") for line in drc)
        report_file=physical/f"JK_FF_klayout_{label}.json"
        report_gds=json.loads(report_file.read_text())
        gds=physical/"JK_FF.gds"
        assert hashlib.sha256(gds.read_bytes()).hexdigest()==report_gds["sha256"]
        assert report_gds["top"]=="JK_FF" and report_gds["cells"]["JK_FF"]["channels_mos"]==86
        assert len(report_gds["cells"]["JK_FF"]["ports"])==7
        gdsh.append(gds_geometry(gds))
    assert gdsh[0]==gdsh[1],gdsh
    report.update(drc_por_corrida=0,lvs_por_corrida="coincidencia única",
                  gds_hash_geometrico=gdsh[0],klayout_por_corrida="86 MOS y siete puertos")
    dest=main.parent/"cotejo_reproduccion.json"
    dest.write_text(json.dumps(report,indent=2,ensure_ascii=False)+"\n")
    print(json.dumps(report,indent=2,ensure_ascii=False))


if __name__=="__main__":
    main=Path(sys.argv[1]).resolve()
    comparison(main)
    if len(sys.argv)>2:
        verify(main,Path(sys.argv[2]).resolve())
