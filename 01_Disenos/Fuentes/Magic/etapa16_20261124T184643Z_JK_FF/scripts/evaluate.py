"""Evalúa cruces, niveles, respuesta interna y barridos del JK."""
import argparse
from bisect import bisect_left
from collections import defaultdict
import csv
import gzip
import json
from pathlib import Path

from bench import DEADLINE, FALLS, PRE, RISES, SEQUENCE, STOP
from sim import OFFSETS

MID, LO, HI = .90, .54, 1.26


class Wave:
    def __init__(self, folder):
        with gzip.open(folder/"ondas.tsv.gz","rt") as source:
            header = source.readline().lower().split()
            self.data = [[] for _ in header]
            for line in source:
                values = line.split()
                if values:
                    for dest, value in zip(self.data,values):
                        dest.append(float(value))
        self.t = [x*1e9 for x in self.data[0]]
        self.by_name = dict(zip(header[1:],self.data[1:]))

    def choose(self, key, probes):
        signals = {pin:self.by_name[f"v({net}_{key})"]
                   for pin,net in (("j","j"),("k","k"),("clk","clk"),("q","q"),("qbar","qb"))}
        signals.update({probe:self.by_name[f"v(x{key}.{net})"] for probe,net in probes.items()})
        return signals

    def window(self, start, stop):
        return range(bisect_left(self.t,start),bisect_left(self.t,stop))

    def crossings(self, values, start, stop, threshold=MID):
        result = []
        for i in self.window(start,stop):
            if i == 0:
                continue
            a,b = values[i-1:i+1]
            if (a >= threshold) != (b >= threshold):
                t = self.t[i-1] + (threshold-a)/(b-a)*(self.t[i]-self.t[i-1])
                if start <= t < stop:
                    result.append((t, int(b >= threshold)))
        return result

    def logic(self, values, t):
        return int(values[bisect_left(self.t,t)] >= MID)

    def in_band(self, values, bit, i):
        v = values[i]
        return v >= HI if bit else v <= LO

    def pair(self, signals, bit, start, stop):
        indices = self.window(start,stop)
        return bool(indices) and all(self.in_band(signals["q"],bit,i) and
            self.in_band(signals["qbar"],1-bit,i) for i in indices)

    def capture(self, s, initial, target, rise, end):
        expected = [] if target == initial else [target]
        q = self.crossings(s["q"],rise,end)
        qb = self.crossings(s["qbar"],rise,end)
        correct = ([edge for t,edge in q] == expected and
                   [edge for t,edge in qb] == [1-e for e in expected] and
                   self.pair(s,target,rise+DEADLINE,end))
        dtq = q[0][0]-rise if len(q)==1 else None
        dtqb = qb[0][0]-rise if len(qb)==1 else None
        errors = [i for i in self.window(rise,end)
                  if not (self.in_band(s["q"],target,i) and self.in_band(s["qbar"],1-target,i))]
        settle = self.t[errors[-1]+1]-rise if errors and errors[-1]+1 < len(self.t) else 0
        return dict(pasa=correct,cruces_q=len(q),cruces_qbar=len(qb),
                    t_clk_q_ns=dtq,t_clk_qbar_ns=dtqb,asentamiento_ns=settle)


def csv_save(path, rows):
    with path.open("w",newline="") as stream:
        output = csv.DictWriter(stream,fieldnames=list(rows[0]))
        output.writeheader()
        output.writerows(rows)


def next_bit(j,k,q):
    return (j and not q) or (not k and q)


def phases(wave, s):
    rows = []
    effective = [list(map(max, s[a],s[b])) for a,b in (("sm","rm"),("ss","rs"))]
    assert all(not (a >= LO and b >= LO) for a,b in zip(s["em"],s["es"]))
    assert all(not (a >= LO and b >= LO) for a,b in zip(*effective))
    phase_rows = [(s["em"],s["es"]),effective]
    for index,(rise,fall) in enumerate(zip(RISES,FALLS),1):
        for edge, time in (("subida",rise),("bajada",fall)):
            for name,(master,slave) in zip(("EN","max(S,R)"),phase_rows):
                closing, opening = (master,slave) if edge=="subida" else (slave,master)
                before = wave.crossings(closing,time-.65,time+7,LO)
                after = wave.crossings(opening,time-.65,time+9,LO)
                closing_edges = [t for t,d in before if d==0]
                opening_edges = [t for t,d in after if d==1]
                assert closing_edges and opening_edges,(edge,time,name,before,after)
                tc,to = closing_edges[0],opening_edges[0]
                assert to > tc, (edge,time,name,tc,to)
                rows.append(dict(ciclo=index,flanco=edge,sonda=name,cierre_ns=tc,
                                 apertura_ns=to,separacion_ns=to-tc))
    return rows


def nominal(path, probes):
    wave = Wave(path/"functional")
    s = wave.choose("func",probes)
    rows,feedback,glitches = [],[],[]
    initial = wave.logic(s["q"],RISES[0]-.1)
    pairs = set()
    for i, (j,k) in enumerate(SEQUENCE):
        rise = RISES[i]
        fall = FALLS[i]
        end = RISES[i+1]-.05 if i+1<len(RISES) else STOP-.05
        bit = int(next_bit(j,k,initial))
        assert (wave.logic(s["j"],rise-.1),wave.logic(s["k"],rise-.1)) == (j,k)
        assert wave.logic(s["d"],rise-.1) == bit
        result = wave.capture(s,initial,bit,rise,end)
        assert result["pasa"], (path,i+1,(j,k,initial,bit),result)
        rows.append(dict(ciclo=i+1,clk_ns=rise,caida_ns=fall,j=j,k=k,q_previo=initial,
                         q_esperado=bit,**result))
        if i:
            pairs.add((j,k,initial,bit))
        if j==k==1:
            node = "qbar"
            q_time, = [t for t,d in wave.crossings(s[node],rise,rise+DEADLINE) if d==1-bit]
            d_time, = [t for t,d in wave.crossings(s["d"],rise,rise+DEADLINE) if d==1-bit]
            feedback.append(dict(ciclo=i+1,ruta="Qbar→AND2→OR2→D",direccion="subida" if not bit else "bajada",
                                 origen_ns=q_time,llegada_ns=d_time,retardo_ns=d_time-q_time))
        if (j,k,initial)==(1,0,0):
            q_time, = [t for t,d in wave.crossings(s["q"],rise,rise+DEADLINE) if d==1]
            term_time, = [t for t,d in wave.crossings(s["b"],rise,rise+DEADLINE) if d==1]
            restores = [t for t,d in wave.crossings(s["d"],rise,rise+DEADLINE) if d==1]
            if restores:
                d_time, = restores
                assert q_time < term_time < d_time
                feedback.append(dict(ciclo=i+1,ruta="Q→AND2→OR2→D (recuperación SET)",
                    direccion="subida",origen_ns=q_time,llegada_ns=d_time,retardo_ns=d_time-q_time))
        # En SET, D debería conservar HIGH durante el cambio de las salidas.
        # La ventana termina antes de las perturbaciones voluntarias de J/K.
        for name in ("d","a","b","qm","sm","rm","ss","rs"):
            crossings = wave.crossings(s[name],rise-.025,rise+DEADLINE)
            for (start,d1),(stop,d2) in zip(crossings,crossings[1:]):
                indices = wave.window(start,stop)
                if indices:
                    values = [s[name][index] for index in indices]
                    glitches.append(dict(ciclo=i+1,sonda=name,sentido="HIGH" if d1 else "LOW",
                        inicio_ns=start,fin_ns=stop,ancho_ns=stop-start,extremo_v=max(values) if d1 else min(values)))
        initial=bit
    assert len(pairs)==8,pairs
    assert sum(row["ruta"].startswith("Qbar") for row in feedback)==6
    assert all(row["retardo_ns"]>0 for row in feedback)
    inputs = json.loads((path/"functional"/"cases.json").read_text())["func"][0]
    # Pruebas dirigidas durante HIGH y LOW, medidas con Q=0 o Q=1.
    for pin in ("j","k"):
        for t,direction in inputs[pin][1]:
            cycle = bisect_left(RISES,t)
            if cycle == 0:
                continue
            rise = RISES[cycle-1]
            jk = SEQUENCE[cycle-1]
            q = rows[cycle-1]["q_esperado"]
            if (t != rise+10.5 or (pin=="j" and q!=0) or (pin=="k" and (q!=1 or jk[0]!=0))):
                continue
            dest = wave.crossings(s["d"],t,t+2.65)
            if len(dest)==1:
                arrival,edge = dest[0]
                feedback.append(dict(ciclo=cycle,ruta=f"{pin.upper()}→{'INV→' if pin=='k' else ''}AND2→OR2→D",
                                     direccion="subida" if edge else "bajada",origen_ns=t,
                                     llegada_ns=arrival,retardo_ns=arrival-t))
    startup_rows = []
    boot = Wave(path/"startup")
    for bit in (0,1):
        sb = boot.choose(f"boot{bit}",probes)
        before = boot.logic(sb["q"],23.9)
        result = boot.capture(sb,before,bit,24,80.95)
        expected_qb = [] if boot.logic(sb["qbar"],23.9)==1-bit else [1-bit]
        qb = boot.crossings(sb["qbar"],24,80.95)
        assert [d for t,d in qb]==expected_qb
        assert ([d for t,d in boot.crossings(sb["q"],24,80.95)] ==
                ([] if before==bit else [bit]) and boot.pair(sb,bit,34,80.95)), (path,bit,result)
        result["pasa"] = True
        startup_rows.append(dict(bit=bit,q_antes_v=sb["q"][bisect_left(boot.t,23.9)],
                                 qbar_antes_v=sb["qbar"][bisect_left(boot.t,23.9)],**result))
    csv_save(path/"captura.csv",rows)
    csv_save(path/"fases.csv",phases(wave,s))
    csv_save(path/"realimentacion.csv",feedback)
    csv_save(path/"arranque.csv",startup_rows)
    if glitches:
        csv_save(path/"pulsos_internos.csv",glitches)
    else:
        (path/"pulsos_internos.csv").write_text("ciclo,sonda,sentido,inicio_ns,fin_ns,ancho_ns,extremo_v\n")
    change_phases = {pin:{"HIGH":0,"LOW":0} for pin in ("j","k")}
    for pin in change_phases:
        for time,_ in inputs[pin][1]:
            change_phases[pin]["HIGH" if wave.logic(s["clk"],time) else "LOW"] += 1
        assert all(change_phases[pin].values()), (pin,change_phases)
    return dict(flancos=len(rows),filas_excitacion=len(pairs),toggles=6,arranques=len(startup_rows),
                cambios_entradas_por_fase=change_phases,
                pulsos_internos=len(glitches),secuencia=[row["q_esperado"] for row in rows])


def timing_rows(folder, d_probe):
    rows = []
    wave = Wave(folder)
    for key,(_,meta) in json.loads((folder/"cases.json").read_text()).items():
        s = wave.choose(key,{"d":d_probe})
        initial,target = meta["initial"],meta["target"]
        assert wave.pair(s,initial,25,27.9),(folder,key,meta)
        pre = wave.pair(s,initial,39,51.94)
        main = wave.capture(s,initial,target,52,73.95)
        rows.append(dict(**meta,previo_correcto=pre,**main))
        rows[-1]["pasa"] &= pre
    return rows


def sweep(path, d_probe, fast):
    source = path/"temporal_klu" if fast else path
    rows = []
    for folder in sorted(p for p in source.iterdir() if p.is_dir() and p.name.split("_")[0] in OFFSETS):
        rows.extend(timing_rows(folder,d_probe))
    groups = defaultdict(list)
    for row in rows:
        groups[(row["kind"],row["pin"],row["target"])].append(row)
    assert len(groups)==12 and len(rows)==4*(len(OFFSETS["setup"])+len(OFFSETS["hold"])) + 2*(len(OFFSETS["high"])+len(OFFSETS["low"]))
    limits = []
    for (kind,pin,target), samples in sorted(groups.items()):
        samples.sort(key=lambda p:p["offset_ns"])
        classified = [i["pasa"] for i in samples]
        assert True in classified and False in classified and classified[-1],(kind,pin,target,classified)
        last_fail = max(i for i,pasa in enumerate(classified) if not pasa)
        monotone = not any(classified[:last_fail])
        limits.append(dict(medida=kind,pin=pin,bit=target,
                           fallo_ns=samples[last_fail]["offset_ns"],
                           pasa_ns=samples[last_fail+1]["offset_ns"],
                           monotono=monotone))
    csv_save(path/"barridos.csv",rows)
    csv_save(path/"limites.csv",limits)
    return len(rows)


def evaluate(run, mode, scope, fast):
    path=run/mode
    nodes=PRE if mode=="pre" else json.loads((run/"fisico"/"sondas_rc.json").read_text())
    summary={}
    if scope in ("functional","all"):
        summary.update(nominal(path,nodes))
    if scope in ("timing","all"):
        summary["puntos_temporales"]=sweep(path,nodes["d"],fast)
    target=path/("resultados.json" if scope=="all" else f"resultados_{scope}.json")
    target.write_text(json.dumps(summary,indent=2)+"\n")
    print(mode,scope,summary)


if __name__ == "__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("run",type=Path)
    parser.add_argument("mode",choices=("pre","post"))
    parser.add_argument("scope",choices=("functional","timing","all"),nargs="?",default="all")
    parser.add_argument("--fast-timing",action="store_true")
    args=parser.parse_args()
    evaluate(args.run,args.mode,args.scope,args.fast_timing)
