"""Mide fases, rutas de excitación, realimentación y márgenes observados."""
from collections import defaultdict
import json
from pathlib import Path
import sys

from evaluate import MID, VLO, Waves, write_csv


def event_in(edgelist, direction, begin, end):
    return next((time for time,polarity in edgelist
                 if polarity==direction and begin<=time<end), None)


def measure(folder):
    w = Waves(folder)
    rises, falls = (w.case[key] for key in ("rises","falls"))
    edges = {name:w.edges(name) for name in w.values}
    low_edges = {name:w.edges(name,VLO) for name in w.values if name.startswith(("em","es","sm","rm","ss","rs"))}
    phase_rows, margin_rows, path_rows, feedback_rows, reset_rows = [], [], [], [], []
    stats = defaultdict(list)
    for i,(rise,fall) in enumerate(zip(rises,falls)):
        next_edge = rises[i+1] if i+1<len(rises) else w.case["stop"]
        phases, local = {}, []
        for bit in range(4):
            ck = event_in(edges[f"clk{bit}"],1,rise-.2,min(fall,rise+2))
            cf = event_in(edges[f"clk{bit}"],0,fall-.2,min(next_edge,fall+2))
            assert ck is not None and cf is not None
            local.append(ck)
            get = lambda pin, polarity, a, b: event_in(low_edges[f"{pin}{bit}"],polarity,a,b)
            mo, so = get("em",0,rise-.2,fall), get("es",1,rise-.2,fall)
            sc, mc = get("es",0,fall-.2,next_edge), get("em",1,fall-.2,next_edge)
            master_close = [get(pin,0,rise-.2,fall) for pin in ("sm","rm")]
            slave_open = [get(pin,1,rise-.2,fall) for pin in ("ss","rs")]
            slave_close = [get(pin,0,fall-.2,next_edge) for pin in ("ss","rs")]
            master_open = [get(pin,1,fall-.2,next_edge) for pin in ("sm","rm")]
            assert None not in (mo,so,sc,mc)
            phase = dict(edge=i+1,bit=bit,external_rise_ns=rise,clock_path_ns=ck-rise,
                         clock_fall_path_ns=cf-fall,high_at_receiver_ns=cf-ck,
                         en_nonoverlap_rise_ns=so-mo,en_nonoverlap_fall_ns=mc-sc)
            for edge,older,newer in (("rise",master_close,slave_open),("fall",slave_close,master_open)):
                old = [t for t in older if t is not None]
                new = [t for t in newer if t is not None]
                phase[f"sr_nonoverlap_{edge}_ns"] = min(new)-max(old) if old and new else ""
            phase_rows.append(phase)
            phases[bit] = (ck,mo,mc)
            if i < 2:
                continue
            for pin in ("j","k","d"):
                name = f"{pin}{bit}"
                before = [time for time,_ in edges[name] if time<ck]
                after = [time for time,_ in edges[name] if ck<=time<next_edge]
                if not before and not after:
                    continue
                prev = max(before) if before else None
                first = min(after) if after else None
                margin_rows.append(dict(edge=i+1, bit=bit,node=name,
                    setup_observed_ns=ck-prev if prev is not None else "",
                    hold_observed_ns=first-ck if first is not None else "",
                    to_master_close_from_last_ns=mo-prev if prev is not None else "",
                    from_master_close_to_next_ns=first-mo if first is not None else "",
                    changes_after_rise=len(after)))
            jb, kb = (w.at(f"{pin}{bit}",rise-.2) > MID for pin in ("j","k"))
            stable_inputs = not any(rise-.2 <= t < rise+8 for pin in ("j","k") for t,_ in edges[f"{pin}{bit}"])
            if jb and kb and stable_inputs:
                complement_edges = [(t,p) for t,p in edges[f"qb{bit}"] if rise<=t<rise+10]
                if len(complement_edges)==1:
                    start, polarity = complement_edges[0]
                    stop = event_in(edges[f"d{bit}"],polarity,start,rise+10)
                    if stop is not None:
                        feedback_rows.append(dict(edge=i+1,bit=bit,source=f"qb{bit}",destination=f"d{bit}",
                                                  polarity=polarity,delay_ns=stop-start))
        stats["clock_skew_ns"].append(max(local)-min(local))
        stats["clock_path_ns"].extend(ck-rise for ck in local)
        if i < 2 or w.at("rst",rise-.2)>MID:
            continue
        # Cada arco requiere un cruce único del destino. Las ventanas con
        # pulsos por reconvergencia se conservan en los vectores sin asignarles
        # un retardo de propagación como si fueran un cambio monótono.
        route_end = min(fall, rise+10, next((t for t,_ in edges["rst"] if t>rise), fall))
        arcs = [
            ("q0","j1"),("q0","k1"),("q0","t2"),("q1","t2"),("t2","t3"),("q2","t3"),
            ("t2","j2"),("t2","k2"),("t3","j3"),("t3","k3"),
            ("q0","j2"),("q0","k2"),("q0","j3"),("q0","k3"),
            ("q1","j2"),("q1","k2"),("q1","j3"),("q1","k3"),("q2","j3"),("q2","k3"),
        ]
        for path in arcs:
            source, target = path
            inputs = [(t,p) for t,p in edges[source] if rise<=t<route_end]
            outputs = [(t,p) for t,p in edges[target] if rise<=t<route_end]
            if len(inputs)==len(outputs)==1 and inputs[0][1]==outputs[0][1] and inputs[0][0]<outputs[0][0]:
                start, polarity = inputs[0]
                stop = outputs[0][0]
                # Para T de múltiples entradas, registrar estas diferencias
                # con la condición real de la captura y no como cota aislada.
                path_rows.append(dict(edge=i+1,source=source,destination=target,
                                      polarity=polarity,delay_ns=stop-start,
                                      from_clock_ns=stop-rise))
    for event,polarity in edges["rst"]:
        next_rise = next((rise for rise in rises if rise>event),w.case["stop"])
        for node in ("nrst", *(f"{pin}{bit}" for pin in ("j","k") for bit in range(4))):
            results = [(t,d) for t,d in edges[node] if event<=t<next_rise]
            for t,d in results:
                reset_rows.append(dict(reset_ns=event,reset_direction=polarity,node=node,
                                      polarity=d,delay_ns=t-event,until_capture_ns=next_rise-t))
    for title,rows in (("fases",phase_rows),("margenes",margin_rows),("excitacion",path_rows),
                       ("realimentacion",feedback_rows),("reset",reset_rows)):
        if rows:
            write_csv(folder/f"{title}.csv",rows)
    for row in phase_rows:
        for key in ("en_nonoverlap_rise_ns","en_nonoverlap_fall_ns","sr_nonoverlap_rise_ns","sr_nonoverlap_fall_ns"):
            if row[key]!="":
                stats[key].append(row[key])
    for row in margin_rows:
        if row["node"].startswith(("j","k")):
            for key in ("setup_observed_ns","hold_observed_ns","from_master_close_to_next_ns"):
                if row[key]!="":
                    stats[key].append(row[key])
    for key,rows in (("excitation_ns",path_rows),("feedback_ns",feedback_rows),("reset_ns",reset_rows)):
        stats[key].extend(row["delay_ns"] for row in rows)
    summary = {key:dict(min=min(values),max=max(values),samples=len(values))
               for key,values in stats.items() if values}
    (folder/"temporizacion.json").write_text(json.dumps(summary,indent=2)+"\n")
    print(folder,summary)
    return summary


if __name__=="__main__":
    measure(Path(sys.argv[1]))
