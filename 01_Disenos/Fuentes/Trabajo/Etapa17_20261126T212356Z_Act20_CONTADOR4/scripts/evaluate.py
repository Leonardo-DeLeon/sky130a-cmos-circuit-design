"""Comprueba cada captura, todas las ventanas de retención y los cruces."""
import argparse
from bisect import bisect_left
import csv
import gzip
import json
from pathlib import Path

BITS = tuple(f"q{i}" for i in range(4))
VLO, VHI, MID = .54, 1.26, .90


class Waves:
    def __init__(self, folder):
        meta = json.loads((folder/"caso.json").read_text())
        with gzip.open(folder/"ondas.tsv.gz", "rt") as wave:
            headings = wave.readline().lower().split()
            self.values = {key: [] for key in meta["signals"]}
            self.time = []
            columns = [(headings.index(f"v({net})"), self.values[key])
                       for key, net in meta["signals"].items()]
            for line in wave:
                row = [float(value) for value in line.split()]
                self.time.append(row[0]*1e9)
                for index, vector in columns:
                    vector.append(row[index])
        self.case = meta["case"]
        assert self.time[-1] >= self.case["stop"]-1e-5

    def at(self, key, time):
        j = bisect_left(self.time, time)
        y = self.values[key]
        if j == 0:
            return y[0]
        if j == len(y):
            return y[-1]
        a, b = self.time[j-1:j+1]
        return y[j-1] + (time-a)/(b-a)*(y[j]-y[j-1])

    def edges(self, key, threshold=MID):
        vector = self.values[key]
        return [(a+(threshold-u)/(v-u)*(b-a), int(v > u))
                for a, b, u, v in zip(self.time,self.time[1:],vector,vector[1:])
                if (u < threshold <= v) or (v < threshold <= u)]

    def bounds(self, key, start, finish):
        a, b = bisect_left(self.time,start), bisect_left(self.time,finish)
        levels = [self.at(key,start), *self.values[key][a:b], self.at(key,finish)]
        return min(levels), max(levels)

    def bits(self, time, keys=BITS):
        def level(node):
            value = self.at(node,time)
            return "0" if value <= VLO else "1" if value >= VHI else "X"
        return "".join(level(key) for key in reversed(keys))


def write_csv(path, rows):
    with path.open("w", newline="") as output:
        writer = csv.DictWriter(output, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def evaluate(folder, aperture=None):
    w = Waves(folder)
    case = w.case
    rises = case["rises"]
    falls = case["falls"]
    clocks = w.edges("clk")
    assert len(clocks) == len(rises)+len(falls)
    assert all(abs(a-b)<1e-4 for (a,_),b in zip(clocks,sorted(rises+falls)))
    outs = (*BITS, *(f"qb{i}" for i in range(4)))
    events = {node:w.edges(node) for node in outs}
    bands = {node:(w.edges(node,VLO),w.edges(node,VHI)) for node in outs}
    measures, codes = [], []
    before = None
    errors = []
    for i, rise in enumerate(rises):
        reset = case["initial_rst"]
        for time, value in case["reset"]:
            if time <= rise:
                reset = value
        if aperture is not None and i == 2:
            reset = aperture
        state = 0 if reset else (before+1)%16 if before is not None else None
        expected = f"{state:04b}" if state is not None else "XXXX"
        next_rise = rises[i+1]-.05 if i+1 < len(rises) else case["stop"]
        deadline = rise+case["deadline"]
        observed = w.bits(deadline)
        initial = w.bits(rise)
        complement = w.bits(deadline, outs[4:])
        row = dict(edge=i+1, clock_ns=rise, reset=reset, previous=initial,
                   expected=expected, observed=observed, qbar=complement)
        issues, valid_delays, crossings, settlements = [], [], [], []
        for idx, node in enumerate(outs):
            bit = idx%4
            departures = [(t,d) for t,d in events[node] if rise <= t < next_rise]
            if idx < 4:
                crossings.extend((t,bit,d) for t,d in departures)
                row[f"{node}_crossings"] = len(departures)
                row[f"{node}_delay_ns"] = ""
                row[f"{node}_settle_ns"] = ""
            if state is None or i < case["verify_from"]:
                continue
            want = ((state >> bit)&1) ^ int(idx>=4)
            lo,hi = w.bounds(node,deadline,next_rise)
            if (not want and hi>VLO) or (want and lo<VHI):
                issues.append(f"{node}:nivel_o_retencion")
            elif idx < 4:
                band = [t for t,d in bands[node][want] if rise <= t <= deadline and d==want]
                settled = max([rise,*band])-rise
                row[f"{node}_settle_ns"] = settled
                settlements.append(settled)
            start = ((before >> bit)&1) ^ int(idx>=4) if before is not None else None
            # El paso de arranque puede requerir una segunda captura. Se
            # registra cada transición y se exige nivel y retención al salir.
            if i > case["verify_from"] and start is not None:
                count = int(start != want)
                if len(departures) != count or any(t > deadline or d != want for t,d in departures):
                    issues.append(f"{node}:cruces")
            if idx < 4 and len(departures)==1:
                delay = departures[0][0]-rise
                row[f"{node}_delay_ns"] = delay
                valid_delays.append(delay)
        row["settle_ns"] = max(settlements,default="")
        row["bit_span_ns"] = max(valid_delays)-min(valid_delays) if valid_delays else ""
        initial_analog = sum((w.at(node,rise) >= MID)<<bit for bit,node in enumerate(BITS))
        code = initial_analog
        for time, bit, level in sorted(crossings):
            code = (code & ~(1<<bit)) | (level<<bit)
            codes.append(dict(edge=i+1, ns=time, delay_ns=time-rise, bit=bit, level=level,
                              code=f"{code:04b}", expected=expected, after_deadline=time>deadline,
                              after_fall=time>=falls[i]))
            if i >= case["verify_from"] and case["deadline"] < falls[i]-rise and time >= falls[i]:
                issues.append(f"q{bit}:cruce_despues_de_bajada")
        row["issues"] = " ".join(dict.fromkeys(issues))
        if issues:
            errors.append((i+1,row["issues"]))
        measures.append(row)
        before = state
    write_csv(folder/"captura.csv", measures)
    if codes:
        write_csv(folder/"codigos_transitorios.csv", codes)
    startup = []
    for t in (w.time[0], 16, rises[0]-.2, rises[0]+case["deadline"], rises[1]+case["deadline"]):
        startup.append(dict(ns=t, q=w.bits(t), qb=w.bits(t,outs[4:]),
                            **{n:f"{w.at(n,t):.7g}" for n in outs}))
    write_csv(folder/"estado_inicial.csv", startup)
    result = dict(pass_count=len(rises)-case["verify_from"]-len(errors),
                  checked=len(rises)-case["verify_from"], ok=not errors, errors=errors,
                  first_reset_observed=measures[0]["observed"],
                  second_reset_observed=measures[1]["observed"])
    (folder/"resultado.json").write_text(json.dumps(result,indent=2)+"\n")
    print(f"{folder.parent.name}/{folder.name}: {result['pass_count']}/{result['checked']} · "
          f"arranque {result['first_reset_observed']} → {result['second_reset_observed']}", flush=True)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("folder",type=Path)
    parser.add_argument("--aperture",type=int,choices=(0,1))
    args = parser.parse_args()
    raise SystemExit(0 if evaluate(args.folder,args.aperture)["ok"] else 1)
