"""Evaluate DC arithmetic, settled transients, crossings, pulses and delays."""
import argparse
from bisect import bisect_left, bisect_right
from collections import Counter
import csv
from itertools import product
import json
from pathlib import Path

from banco import BATCH_COUNT, BATCH_PS, CARRIES, INPUTS, OUTPUTS, VDD, XSCHEM_BATCH, bits

THRESHOLD = VDD / 2
LEVELS = {0: (-0.05, 0.36), 1: (1.44, 1.85)}
WINDOW_PS = 1000
FA_SIGNALS = ('S','Cout','S1','C1','C2')
RCA_SIGNALS = (*OUTPUTS, *CARRIES)


def save_csv(path, rows, fields=None):
    if fields is None:
        fields = list(rows[0])
    with open(path, 'w', newline='') as stream:
        writer = csv.DictWriter(stream, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)


def save_json(path, data):
    Path(path).write_text(json.dumps(data, indent=2) + '\n')


def expected(state, is_fa):
    a, b, cin = state
    total = a + b + cin
    if is_fa:
        return dict(zip(FA_SIGNALS, (total % 2, total // 2, a ^ b, a & b, (a ^ b) & cin)))
    carries = [((a % (2**i)) + (b % (2**i)) + cin) // (2**i) for i in range(1,4)]
    return dict(zip(RCA_SIGNALS, (*((total >> i) & 1 for i in range(5)), *carries)))


def valid(v, level):
    lo, hi = LEVELS[level]
    return lo <= v <= hi


def validate_dc(mode):
    summary, table = {}, []
    with open(f'RCA4_{mode}_dc.tsv') as stream:
        for i, (state, line) in enumerate(zip(product(range(16), range(16), range(2)), stream)):
            idx, *row = map(float, line.split())
            assert idx == i and len(row) == len(INPUTS) + len(RCA_SIGNALS), (i, row)
            inputs, voltages = row[:len(INPUTS)], dict(zip(RCA_SIGNALS, row[len(INPUTS):]))
            actual = sum((voltages[p] >= THRESHOLD) << j for j,p in enumerate(OUTPUTS))
            logic = expected(state, False)
            levels_ok = {p: valid(v, logic[p]) for p,v in voltages.items()}
            inputs_ok = all(abs(v - x*VDD) < 1e-6 for v,x in zip(inputs, bits(state)))
            for p, level in logic.items():
                rec = summary.setdefault(p, {'VOL_max_V': -1e9, 'VOH_min_V': 1e9})
                v = voltages[p]
                if level == 0:
                    rec['VOL_max_V'] = max(rec['VOL_max_V'], v)
                else:
                    rec['VOH_min_V'] = min(rec['VOH_min_V'], v)
            table.append(dict(caso=i, A=state[0], B=state[1], Cin=state[2],
                              esperado=sum(state), medido=actual,
                              valido=inputs_ok and actual == sum(state) and all(levels_ok.values()),
                              **{f'{p}_V': v for p,v in voltages.items()}))
        assert not stream.read().strip(), 'more than 512 DC points'
    assert len(table) == 512, len(table)
    save_csv(f'{mode}_dc.csv', table)
    return dict(casos=len(table), validos=sum(x['valido'] for x in table), limites=summary)


def waveform(path, input_names, output_names, extras=()):
    with open(path) as stream:
        hdr = stream.readline().lower().split()
        discarded = [hdr.index(name) for name in extras]
        for index in sorted(discarded, reverse=True):
            hdr.pop(index)
        expected_hdr = ['time', *(f'v({p.lower()})' for p in input_names)]
        assert hdr[:len(expected_hdr)] == expected_hdr, hdr
        for col, p in zip(hdr[len(expected_hdr):], output_names):
            assert col in (f'v({p.lower()})', f'v(xdut.{p.lower()})'), (col, p)
        names = (*input_names, *output_names)
        assert len(hdr) == 1 + len(names)
        time = []
        values = {name: [] for name in names}
        arr = list(values.values())
        for line in stream:
            t, *row = map(float, line.split())
            for index in sorted(discarded, reverse=True):
                row.pop(index-1)
            assert len(row) == len(names)
            time.append(t * 1e12)
            for col,v in zip(arr,row):
                col.append(v)
    assert len(time) > 1000 and all(a <= b for a,b in zip(time,time[1:])), path
    return time, values


def interpolate(t0, t1, v0, v1, threshold):
    return t0+(t1-t0)*(threshold-v0)/(v1-v0) if v1 != v0 else t1


def crossings(times, values, left, right, threshold=THRESHOLD):
    edges = []
    for i in range(max(1,left),right):
        old, new = values[i-1] >= threshold, values[i] >= threshold
        if old != new:
            t = interpolate(times[i-1], times[i], values[i-1], values[i], threshold)
            edges.append((t,int(new),i))
    return edges


def settle(times, values, first, last, level, origin):
    lo, hi = LEVELS[level]
    for i in range(last - 1, first-1, -1):
        v = values[i]
        if v < lo or v > hi:
            if i+1 == last:
                return None
            t = interpolate(times[i], times[i+1], v, values[i+1], lo if v<lo else hi)
            return max(0.0, t-origin)
    return 0.0


PULSE_FIELDS = 'caso clase senal tipo nivel_espurio inicio_ps fin_ps ancho_ps amplitud_V extremo_V'.split()
CROSS_FIELDS = 'caso clase senal ps sentido'.split()


def transient(prefix, is_fa=False):
    signals = FA_SIGNALS if is_fa else RCA_SIGNALS
    inputs = ('A','B','Cin') if is_fa else INPUTS
    mode = 'FA' if is_fa else 'RCA4'
    if is_fa or prefix == 'TB_RCA4':
        suffix = '' if is_fa else f'_{XSCHEM_BATCH:02d}'
        schedule = json.loads(Path(f'estimulos_{mode}{suffix}.json').read_text())
        times, trace = waveform(f'{prefix}_tran.tsv', inputs, signals)
    else:
        times, trace = batch_waveform(prefix, inputs, signals)
        schedule = []
        for batch in range(BATCH_COUNT):
            for item in json.loads(Path(f'estimulos_{mode}_{batch:02d}.json').read_text()):
                item['inicio_ps'] += batch * BATCH_PS
                item['fin_ps'] += batch * BATCH_PS
                schedule.append(item)
    records, pulse_rows, cross_rows = [], [], []
    valid_cases = set()
    for item in schedule:
        number, label = item['caso'],item['clase']
        origin, end = item['inicio_ps'],item['fin_ps']
        start_lo = bisect_left(times, origin - WINDOW_PS)
        start_hi = bisect_left(times, origin)
        finish_lo = bisect_left(times, end - 100 - WINDOW_PS)
        finish_hi = bisect_right(times, end - 100)
        assert start_lo < start_hi and finish_lo < finish_hi
        old, new = expected(item['origen'],is_fa),expected(item['destino'],is_fa)
        observed_in = bits(item['origen'], is_fa)
        observed_out = bits(item['destino'], is_fa)
        input_ok = all(abs(trace[p][i]-v*VDD) <= 1e-6
                       for pts, vals in ((range(start_lo,start_hi),observed_in),
                                         (range(finish_lo,finish_hi),observed_out))
                       for p,v in zip(inputs,vals) for i in pts)
        trigger = None
        if len(item['desfases_ps']) == 1:
            pin = next(iter(item['desfases_ps']))
            hits = crossings(times,trace[pin],start_hi,finish_hi)
            assert len(hits) == 1, (item,hits)
            trigger = hits[0][0]
        case_ok = input_ok
        for p in signals:
            v = trace[p]
            ok = (all(valid(x,old[p]) for x in v[start_lo:start_hi])
                  and all(valid(x,new[p]) for x in v[finish_lo:finish_hi]))
            case_ok &= ok
            edges = crossings(times,v,start_hi,finish_hi)
            dur = settle(times,v,start_hi,finish_hi,new[p],origin)
            delay = None
            if trigger is not None and old[p] != new[p] and edges and edges[-1][1] == new[p]:
                delay = edges[-1][0]-trigger
            records.append(dict(caso=number,clase=label,senal=p,origen=old[p],destino=new[p],
                                valido=ok,cruces=len(edges),min_V=min(v[start_hi:finish_hi]),
                                max_V=max(v[start_hi:finish_hi]),asentamiento_ps=dur,retardo_ps=delay))
            for t,d,_ in edges:
                cross_rows.append(dict(caso=number,clase=label,senal=p,ps=t-origin,sentido=d))
            for l,r in zip(edges[:-1:2],edges[1::2]):
                t0, level, i0 = l
                t1, _, i1 = r
                vals = [THRESHOLD,*v[i0:i1]]
                extreme = max(vals) if level else min(vals)
                pulse_rows.append(dict(caso=number,clase=label,senal=p,
                                       tipo='nivel_constante' if old[p]==new[p] else 'recruce',
                                       nivel_espurio=level,inicio_ps=t0-origin,fin_ps=t1-origin,
                                       ancho_ps=t1-t0,amplitud_V=extreme if level else VDD-extreme,
                                       extremo_V=extreme))
        if case_ok:
            valid_cases.add(number)
    save_csv(f'{prefix}_medidas.csv',records)
    save_csv(f'{prefix}_cruces.csv',cross_rows,CROSS_FIELDS)
    save_csv(f'{prefix}_glitches.csv',pulse_rows,PULSE_FIELDS)
    include = lambda x: x is not None
    signal_summary = {}
    for p in signals:
        rec = [x for x in records if x['senal']==p]
        pp = [x for x in pulse_rows if x['senal']==p]
        directed = [x for x in rec if x['clase'].startswith('propaga_Cin')]
        delays = lambda subset: [r['retardo_ps'] for r in subset if include(r['retardo_ps'])]
        signal_summary[p] = dict(pulsos=len(pp),mayor_pulso=max(pp,key=lambda x:x['ancho_ps'],default=None),
                                 asentamiento_max_ps=max((x['asentamiento_ps'] for x in rec if include(x['asentamiento_ps'])),default=None),
                                 retardo_max_ps=max(delays(rec),default=None),
                                 cin_subida_max_ps=max(delays([x for x in directed if x['clase'].endswith('subida')]),default=None),
                                 cin_bajada_max_ps=max(delays([x for x in directed if x['clase'].endswith('bajada')]),default=None))
    first_case = [x for x in pulse_rows if x['caso']==0 and x['senal']=='Cout'] if is_fa else []
    groups = dict(Counter(row['clase'] for row in schedule))
    failures = [x['caso'] for x in schedule if x['caso'] not in valid_cases]
    return dict(casos=len(schedule), validos=len(valid_cases), fallos=failures,
                clases=groups, por_senal=signal_summary, referencia_111_a_101=first_case)


def batch_waveform(prefix, inputs, signals):
    times, trace = [], {k:[] for k in (*inputs,*signals)}
    for batch in range(BATCH_COUNT):
        t, v = waveform(f'{prefix}_tran_{batch:02d}.tsv',inputs,signals)
        assert abs(t[-1] - BATCH_PS) < 1e-3, (prefix,batch,t[-1])
        times.extend(x + batch*BATCH_PS for x in t)
        for key in trace:
            trace[key].extend(v[key])
    return times, trace


def compare_bench():
    ptime, p = waveform(f'RCA4_pre_tran_{XSCHEM_BATCH:02d}.tsv', INPUTS, RCA_SIGNALS)
    xtime, x = waveform('TB_RCA4_tran.tsv', INPUTS, RCA_SIGNALS)
    assert len(ptime) == len(xtime), (len(ptime),len(xtime))
    dt = max(abs(a-b) for a,b in zip(ptime,xtime))
    dv = {k:max(abs(a-b) for a,b in zip(p[k],x[k])) for k in p}
    return dict(muestras=len(ptime), dt_max_ps=dt, dv_max_V=dv,
                valido=dt < 1e-4 and max(dv.values()) < 1e-5)


def compare_metrics():
    def read(mode):
        with open(f'RCA4_{mode}_medidas.csv') as stream:
            return list(csv.DictReader(stream))
    out = []
    for pre, post in zip(read('pre'),read('post')):
        record = {k:pre[k] for k in ('caso','clase','senal','origen','destino')}
        assert all(pre[k]==post[k] for k in record)
        for raw in ('cruces','min_V','max_V','asentamiento_ps','retardo_ps'):
            a,b = pre[raw],post[raw]
            record[f'{raw}_pre'] = a
            record[f'{raw}_post'] = b
            record[f'{raw}_delta'] = float(b)-float(a) if a and b else ''
        out.append(record)
    save_csv('comparacion_medidas.csv',out)


def main(mode):
    if mode == 'pre':
        dc = validate_dc(mode)
        tr = transient('RCA4_pre')
        xsch = transient('TB_RCA4')
        cmp = compare_bench()
        ref = {m:transient(f'FA_{m}', True) for m in ('pre','post')}
        targets = {'pre':321.8133543888107,'post':2089.6448418204673}
        errors = {m:abs(r['referencia_111_a_101'][0]['ancho_ps']-targets[m]) for m,r in ref.items()}
        result = dict(dc=dc,transitorio=tr,banco_xschem=xsch,
                      comparacion_xschem=cmp,FA=ref,FA_delta_abs_historico_ps=errors)
        save_json('resultados_pre.json',result)
        print('PRE',dc['validos'],tr['validos'],'XSCHEM',xsch['validos'],cmp,'FA delta ps',errors)
        assert dc['validos'] == 512 and tr['validos']==tr['casos'] and xsch['validos']==xsch['casos']
        assert cmp['valido'] and all(errors[m] / targets[m] < 0.03 for m in targets)
    else:
        dc = validate_dc(mode)
        tr = transient('RCA4_post')
        compare_metrics()
        save_json('resultados_post.json',dict(dc=dc,transitorio=tr))
        print('POST',dc['validos'],tr['validos'],tr['fallos'])
        assert dc['validos'] == 512 and tr['validos']==tr['casos']


if __name__ == '__main__':
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('mode', choices=('pre','post'))
    main(ap.parse_args().mode)
