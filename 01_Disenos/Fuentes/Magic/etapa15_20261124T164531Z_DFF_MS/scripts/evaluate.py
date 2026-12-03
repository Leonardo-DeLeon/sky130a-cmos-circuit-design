"""Evalúa cruces interpolados, captura, retención y caracterización nominal."""
from bisect import bisect_left, bisect_right
from collections import defaultdict
from pathlib import Path
import csv
import gzip
import json
import math
import sys

from bench import BITS, FALLS, RISES, SLEW, PRE, STOP, VDD

MID = .9
LOW = .54
HIGH = 1.26
WINDOW = 5.0
LOGIC = ("q","qb")


def valid(pair, bit):
    high, low = (pair[0],pair[1]) if bit else (pair[1],pair[0])
    return high >= HIGH and low <= LOW


class Wave:
    def __init__(self, path):
        with gzip.open(path, "rt") as stream:
            columns = stream.readline().lower().split()
            rows = [tuple(map(float,line.split())) for line in stream]
        self.t, *vectors = zip(*rows)
        self.t = tuple(t*1e9 for t in self.t)
        self.v = dict(zip(columns[1:],vectors))
        assert len(self.v) == len(columns)-1 and all(map(math.isfinite,self.t))
        assert all(all(map(math.isfinite,series)) for series in self.v.values())

    def slice(self, start, end):
        return slice(bisect_left(self.t,start),bisect_right(self.t,end))

    def pair(self, keys, i):
        return [self.v[key][i] for key in keys]

    def check(self, keys, bit, start, end):
        indices = range(*self.slice(start,end).indices(len(self.t)))
        assert indices
        return all(valid(self.pair(keys,i),bit) for i in indices)

    def cross(self, key, level=MID, start=0, end=None):
        end = self.t[-1] if end is None else end
        values = self.v[key]
        lo = max(0,bisect_left(self.t,start)-1)
        hi = min(len(values)-1,bisect_right(self.t,end))
        events = []
        for i in range(lo,hi):
            a,b = values[i],values[i+1]
            if (a>=level) != (b>=level):
                frac = (level-a)/(b-a)
                t = self.t[i]+frac*(self.t[i+1]-self.t[i])
                if start <= t <= end:
                    events.append((t,int(b>=level)))
        return events

    def edge(self, key, time, direction, level=MID):
        crossings = self.cross(key,level,time-.15,time+.15)
        return next(t for t,d in crossings if d==direction)

    def settle(self, keys, bit, start, end):
        interval = self.slice(start,end)
        for i in range(interval.stop-1,interval.start-1,-1):
            if not valid(self.pair(keys,i),bit):
                return self.t[i+1] if i+1<interval.stop else None
        return self.t[interval.start]

    def ranges(self, keys, bit, start, end):
        interval = self.slice(start,end)
        return [max(abs(x-expected*VDD) for x in self.v[key][interval])
                for key,expected in zip(keys,(bit,1-bit))]


def io(key):
    return dict((net,f"v({net}_{key})") for net in ("d","clk","q","qb"))


def probes(mode, key, nodes):
    items = dict((net,f"v(x{key}.{value.lower()})") for net,value in nodes.items())
    if mode=="direct":
        items["es"]=f"v(clk_{key})"
    return items


def logic(wave, outputs, initial, expected, active, end, start=None):
    beginning = active if start is None else start
    deadline = min(active+WINDOW,end)
    events = [wave.cross(name,start=beginning,end=end) for name in outputs]
    desired_counts = int(initial != expected)
    valid_before = initial is None or wave.check(outputs,initial,beginning-.25,beginning-.01)
    bounded = all(len(series)==desired_counts and (
        not series or (series[0][1]==direction and active <= series[0][0] <= deadline))
        for series,direction in zip(events,(expected,1-expected)))
    settled = wave.check(outputs,expected,deadline,end)
    t_settle = wave.settle(outputs,expected,active,end) if settled else None
    return dict(pass_=valid_before and bounded and settled, prev_valid=valid_before,
                expected=expected, settled=settled, q_cross=events[0], qb_cross=events[1],
                clk_to_q_ns=events[0][0][0]-active if events[0] else None,
                clk_to_qbar_ns=events[1][0][0]-active if events[1] else None,
                settle_ns=t_settle-active if t_settle is not None else None)


def phases(wave, names, active, direction, threshold):
    closing, opening = ("em","es") if direction else ("es","em")
    # El reloj directo tiene EN_S=CLK. Las dos señales pueden empezar a
    # cruzar antes del punto medio de CLK cuando se usa el umbral de 0.54 V.
    edges = {}
    for tag,wanted,edge in (("close",closing,0),("open",opening,1)):
        events = wave.cross(names[wanted],threshold,active-.4,active+3.5)
        edges[tag] = next((t for t,sign in events if sign==edge),None)
    gap = edges["open"]-edges["close"] if None not in edges.values() else None
    return dict(gap_ns=gap,close_ns=edges["close"],open_ns=edges["open"])


def first_cross(wave, name, start, end, direction):
    edges = wave.cross(name,start=start,end=end)
    return next((t-start for t,bit in edges if bit==direction),None)


def functional(folder, mode, nodes):
    wave = Wave(folder/"ondas.tsv.gz")
    names = dict(io("c00"),**probes(mode,"c00",nodes))
    outputs = tuple(names[name] for name in LOGIC)
    capture, phase_data, retention, master = [], [], [], []
    for i,(rise,fall,bit) in enumerate(zip(RISES,FALLS,BITS)):
        edge = wave.edge(names["clk"],rise,1)
        falling = wave.edge(names["clk"],fall,0)
        period_end = RISES[i+1]-.10 if i+1<len(RISES) else STOP
        prior = BITS[i-1] if i else None
        if prior is None:
            t_settle = wave.settle(outputs,bit,edge,period_end)
            item = dict(pass_=wave.check(outputs,bit,edge+WINDOW,period_end), expected=bit,
                         q_cross=wave.cross(outputs[0],start=edge,end=edge+WINDOW),
                         qb_cross=wave.cross(outputs[1],start=edge,end=edge+WINDOW),
                         settle_ns=t_settle-edge if t_settle is not None else None)
        else:
            item = logic(wave,outputs,prior,bit,edge,period_end)
        item.update(rise_ns=edge, cycle=i+1)
        if prior is not None and prior!=bit:
            item["slave_sr_delay_ns"] = first_cross(wave,names["ss" if bit else "rs"],edge,edge+WINDOW,1)
        capture.append(item)
        for direction,t in ((1,edge),(0,falling)):
            phase_data.append(dict(clk_ns=t,direction=direction,
                                   **{"gap54":phases(wave,names,t,direction,LOW),
                                      "gap90":phases(wave,names,t,direction,MID)}))
        high_check = wave.check(outputs,bit,edge+WINDOW,falling-.10)
        low_check = wave.check(outputs,bit,falling-.10,period_end)
        high_d_events = wave.cross(names["d"],start=edge+.1,end=falling-.1)
        high_master_events = wave.cross(names["qm"],start=edge+.1,end=falling-.1)
        q_excur,qb_excur = wave.ranges(outputs,bit,edge+WINDOW,period_end)
        high_master = wave.v[names["qm"]][wave.slice(edge+WINDOW,falling-.1)]
        retention.append(dict(cycle=i+1,high=high_check,low_and_falling=low_check,
                              high_d_events=len(high_d_events),high_master_events=len(high_master_events),
                              q_max_excursion_v=q_excur,qbar_max_excursion_v=qb_excur,
                              qm_span_high_v=max(high_master)-min(high_master)))
        for d_edge,value in wave.cross(names["d"],start=falling,end=period_end):
            end = min(d_edge+4,period_end)
            q_delay = first_cross(wave,names["qm"],d_edge,end,value)
            if q_delay is not None:
                master.append(dict(d_ns=d_edge,bit=value,d_to_qm_ns=q_delay,
                                   d_to_qmb_ns=first_cross(wave,names["qmb"],d_edge,end,1-value),
                                   d_to_master_sr_ns=first_cross(wave,names["sm" if value else "rm"],d_edge,end,1)))
    startup = dict(t0_v=wave.pair(outputs,0),
                   before_first_edge_v=wave.pair(outputs,bisect_left(wave.t,19.8)),
                   crossings_before_first_edge=[wave.cross(n,end=19.8) for n in outputs])
    retention_pass = all(row["high"] and row["low_and_falling"] for row in retention)
    overlaps=sum(e>=LOW and s>=LOW for e,s in zip(wave.v[names["em"]],wave.v[names["es"]]))
    nominal_pass = all(row["pass_"] for row in capture) and retention_pass
    assert sum(row["high_d_events"] for row in retention) > 0
    assert len(master) > 0 and not any(row["high_master_events"] for row in retention)
    result = dict(capture=capture,retention=retention,phases=phase_data,master=master,startup=startup,
                  pass_=nominal_pass, overlap_samples54=overlaps, minimum_phase_gap54_ns=min(row["gap54"]["gap_ns"] for row in phase_data),
                  minimum_phase_gap90_ns=min(row["gap90"]["gap_ns"] for row in phase_data))
    return result


def race(folder, mode, nodes):
    wave = Wave(folder/"ondas.tsv.gz")
    metadata = json.loads((folder/"cases.json").read_text())
    direction = int(metadata["suite"] == "race_rise")
    results = []
    for key,(bit,offset) in zip(metadata["signals"],metadata["params"]):
        names = dict(io(key),**probes(mode,key,nodes))
        edge = wave.edge(names["clk"],40 if direction else 50,direction)
        outputs = tuple(names[n] for n in LOGIC)
        result = logic(wave,outputs,bit,bit,edge,59.7,start=39.3 if direction else 49.3)
        next_active = wave.edge(names["clk"],60,1)
        prior_correct = wave.check(outputs,bit,17,39.3)
        before_next = wave.pair(outputs,bisect_left(wave.t,next_active-.48))
        recovery = any(valid(before_next, value) and logic(
            wave, outputs, value, 1-bit, next_active, 71.9, start=59.65)["pass_"] for value in (0,1))
        result.update(direction=direction, bit=bit, offset_ns=offset, prior_correct=prior_correct,
                      recovery=recovery, clk_ns=edge, phase_gap54_ns=phases(wave,names,edge,direction,LOW)["gap_ns"],
                      phase_gap90_ns=phases(wave,names,edge,direction,MID)["gap_ns"],
                      qm_edge_ns=first_cross(wave,names["qm"],edge-.5,edge+4,1-bit))
        if result["qm_edge_ns"] is not None:
            result["qm_edge_ns"] -= .5
        results.append(result)
    return results


def timing(folder):
    wave = Wave(folder/"ondas.tsv.gz")
    meta = json.loads((folder/"cases.json").read_text())
    rows = []
    for key,(bit,offset) in zip(meta["signals"],meta["params"]):
        names = io(key)
        active = wave.edge(names["clk"],40,1)
        outputs = tuple(names[n] for n in LOGIC)
        result = logic(wave,outputs,1-bit,bit,active,64.95,start=39.7)
        if meta["suite"] in ("setup","hold"):
            nominal_d = 40-offset if meta["suite"]=="setup" else 40+offset
            d_edge = wave.edge(names["d"],nominal_d,bit if meta["suite"]=="setup" else 1-bit)
            actual = active-d_edge if meta["suite"]=="setup" else d_edge-active
        elif meta["suite"]=="high":
            actual = wave.edge(names["clk"],40+offset,0)-active
        else:
            actual = active-wave.edge(names["clk"],40-offset,0)
        result.update(suite=meta["suite"],bit=bit,nominal_ns=offset,measured_ns=actual)
        rows.append(result)
    return rows


def limits(rows):
    grouped = defaultdict(list)
    for row in rows:
        grouped[(row["suite"],row["bit"])].append(row)
    result = []
    for (suite,bit),series in sorted(grouped.items()):
        series.sort(key=lambda row:row["nominal_ns"])
        failures = [i for i,row in enumerate(series) if not row["pass_"]]
        lower_idx = failures[-1] if failures else -1
        upper_idx = lower_idx+1
        def param(idx):
            return series[idx]["nominal_ns"] if 0<=idx<len(series) else None
        result.append(dict(suite=suite,bit=bit,tested_min_ns=param(0),tested_max_ns=param(len(series)-1),
                           fail_ns=param(lower_idx),pass_ns=param(upper_idx),
                           nonmonotone=any(row["pass_"] for row in series[:lower_idx]) if lower_idx>=0 else False,
                           tested=len(series), passed=len(series)-len(failures)))
    return result


def write_csv(path, rows):
    if not rows:
        return
    fieldnames = list(dict.fromkeys(k for row in rows for k in row))
    with path.open("w",newline="") as out:
        writer = csv.DictWriter(out,fieldnames)
        writer.writeheader()
        writer.writerows(rows)


def evaluate(run,mode):
    root = run/mode
    nodes = json.loads((run/"fisico"/"sondas_rc.json").read_text()) if mode=="post" else PRE
    events = functional(root/"functional",mode,nodes)
    races = [item for folder in sorted(root.glob("race_*")) for item in race(folder,mode,nodes)]
    timing_rows = [item for folder in sorted(root.iterdir())
                   if folder.is_dir() and folder.name.split("_")[0] in ("setup","hold","high","low")
                   for item in timing(folder)]
    for name,data in (("captura",events["capture"]),("retencion",events["retention"]),
                      ("fases",events["phases"]),("master",events["master"]),
                      ("race",races),("barridos",timing_rows)):
        write_csv(root/f"{name}.csv",data)
    result = dict(functional=events,race=races,limits=limits(timing_rows))
    (root/"resultados.json").write_text(json.dumps(result,indent=2)+"\n")
    print(mode,"functional",events["pass_"],"gap54",events["minimum_phase_gap54_ns"],
          "gap90",events["minimum_phase_gap90_ns"],"timing cases",len(timing_rows))
    if mode != "direct":
        assert events["pass_"] and events["minimum_phase_gap54_ns"] > 0 and events["overlap_samples54"] == 0
        assert all(row["pass_"] for row in races if row["direction"]==0)
        assert all(row["recovery"] and row["prior_correct"] for row in races)
        assert all(row["pass_ns"] is not None for row in result["limits"])


if __name__ == "__main__":
    evaluate(Path(sys.argv[1]),sys.argv[2])
