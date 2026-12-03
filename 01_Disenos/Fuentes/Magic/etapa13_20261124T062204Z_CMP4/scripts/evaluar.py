"""Evaluate DC arithmetic, settled transients, crossings, pulses and delays."""
import argparse
from bisect import bisect_left, bisect_right
from collections import Counter
import csv
import json
from pathlib import Path

from banco import BATCH_COUNT, BATCH_PS, INTERNALS, INPUTS, OUTPUTS, VDD, XSCHEM_BATCH, bits

THRESHOLD = VDD / 2
LEVELS = {0: (-0.05, 0.36), 1: (1.44, 1.85)}
WINDOW_PS = 1000
CMP_SIGNALS = (*OUTPUTS, *INTERNALS)


def save_csv(path, rows, fields=None):
    if fields is None:
        fields = list(rows[0])
    with open(path, 'w', newline='') as stream:
        writer = csv.DictWriter(stream, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)


def save_json(path, data):
    Path(path).write_text(json.dumps(data, indent=2) + '\n')


def relation(a,b):
    return (int(a>b), int(a==b), int(a<b))


def expected(code):
    a,b=code>>4,code&15
    return dict(zip(CMP_SIGNALS,(*relation(a,b),*relation(a>>2,b>>2),*relation(a&3,b&3))))


def valid(v, level):
    lo, hi = LEVELS[level]
    return lo <= v <= hi


def validate_dc(mode):
    summary, table = {}, []
    with open(f'CMP4_{mode}_dc.tsv') as stream:
        for i,line in enumerate(stream):
            idx, *row = map(float, line.split())
            assert idx == i and len(row) == len(INPUTS) + len(CMP_SIGNALS), (i, row)
            inputs, voltages = row[:len(INPUTS)], dict(zip(CMP_SIGNALS, row[len(INPUTS):]))
            actual = tuple(int(voltages[p] >= THRESHOLD) for p in OUTPUTS)
            logic = expected(i)
            levels_ok = {p: valid(v, logic[p]) for p,v in voltages.items()}
            inputs_ok = all(abs(v - x*VDD) < 1e-6 for v,x in zip(inputs, bits(i)))
            for p, level in logic.items():
                rec = summary.setdefault(p, {'VOL_max_V': -1e9, 'VOH_min_V': 1e9})
                v = voltages[p]
                if level == 0:
                    rec['VOL_max_V'] = max(rec['VOL_max_V'], v)
                else:
                    rec['VOH_min_V'] = min(rec['VOH_min_V'], v)
            wanted = tuple(logic[p] for p in OUTPUTS)
            halves = {}
            for half in ('H','L'):
                pins = [f'{p}_{half}' for p in OUTPUTS]
                halves[f'ideal_{half}'] = ''.join(str(logic[p]) for p in pins)
                halves[f'medido_{half}'] = ''.join(str(int(voltages[p]>=THRESHOLD)) for p in pins)
            table.append(dict(caso=i,A=i>>4,B=i&15,
                              esperado=''.join(map(str,wanted)),medido=''.join(map(str,actual)),
                              alto_unico=sum(actual)==1,
                              valido=inputs_ok and actual==wanted and sum(actual)==1 and all(levels_ok.values()),
                              **halves, **{f'{p}_V': v for p,v in voltages.items()}))
        assert not stream.read().strip(), 'extra DC points'
    assert len(table) == 256, len(table)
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


def transient(prefix):
    signals,inputs = CMP_SIGNALS,INPUTS
    if prefix == 'TB_CMP4':
        schedule = json.loads(Path(f'estimulos_CMP4_{XSCHEM_BATCH:02d}.json').read_text())
        times, trace = waveform(f'{prefix}_tran.tsv', inputs, signals)
    else:
        times, trace = batch_waveform(prefix, inputs, signals)
        schedule = []
        for batch in range(BATCH_COUNT):
            for item in json.loads(Path(f'estimulos_CMP4_{batch:02d}.json').read_text()):
                item['inicio_ps'] += batch * BATCH_PS
                item['fin_ps'] += batch * BATCH_PS
                schedule.append(item)
    records, pulse_rows, cross_rows = [], [], []
    valid_cases = set()
    onehot = []
    for item in schedule:
        number, label = item['caso'],item['clase']
        origin, end = item['inicio_ps'],item['fin_ps']
        start_lo = bisect_left(times, origin - WINDOW_PS)
        start_hi = bisect_left(times, origin)
        finish_lo = bisect_left(times, end - 100 - WINDOW_PS)
        finish_hi = bisect_right(times, end - 100)
        assert start_lo < start_hi and finish_lo < finish_hi
        old, new = expected(item['origen']),expected(item['destino'])
        observed_in = bits(item['origen'])
        observed_out = bits(item['destino'])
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
        output_edges = []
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
                if p in OUTPUTS:
                    output_edges.append((t,p,d))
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
        levels = {p:old[p] for p in OUTPUTS}
        t_prev = origin
        for time,pin,level in sorted(output_edges)+[(end-100,None,None)]:
            count=sum(levels.values())
            if count!=1 and time>t_prev:
                onehot.append(dict(caso=number,clase=label,
                                   relacion_asentada_igual=all(old[p]==new[p] for p in OUTPUTS),
                                   altas=count,patron=''.join(str(levels[p]) for p in OUTPUTS),
                                   inicio_ps=t_prev-origin,fin_ps=time-origin,ancho_ps=time-t_prev))
            if pin:
                levels[pin]=level
            t_prev=time
        if case_ok:
            valid_cases.add(number)
    save_csv(f'{prefix}_medidas.csv',records)
    save_csv(f'{prefix}_cruces.csv',cross_rows,CROSS_FIELDS)
    save_csv(f'{prefix}_glitches.csv',pulse_rows,PULSE_FIELDS)
    save_csv(f'{prefix}_onehot.csv',onehot,
             'caso clase relacion_asentada_igual altas patron inicio_ps fin_ps ancho_ps'.split())
    hazards = {str(k):dict(intervalos=sum(r['altas']==k for r in onehot),
                           mayor=max((r for r in onehot if r['altas']==k),
                                     key=lambda r:r['ancho_ps'],default=None)) for k in (0,2,3)}
    include = lambda x: x is not None
    signal_summary = {}
    for p in signals:
        rec = [x for x in records if x['senal']==p]
        pp = [x for x in pulse_rows if x['senal']==p]
        directed = [x for x in rec if x['retardo_ps'] is not None]
        delays = lambda subset: [r['retardo_ps'] for r in subset if include(r['retardo_ps'])]
        signal_summary[p] = dict(pulsos=len(pp),mayor_pulso=max(pp,key=lambda x:x['ancho_ps'],default=None),
                                 asentamiento_max_ps=max((x['asentamiento_ps'] for x in rec if include(x['asentamiento_ps'])),default=None),
                                 retardo_max_ps=max(delays(rec),default=None),
                                 subida_max_ps=max(delays([x for x in directed if x['destino']==1]),default=None),
                                 bajada_max_ps=max(delays([x for x in directed if x['destino']==0]),default=None))
    groups = dict(Counter(row['clase'] for row in schedule))
    failures = [x['caso'] for x in schedule if x['caso'] not in valid_cases]
    return dict(casos=len(schedule), validos=len(valid_cases), fallos=failures,
                clases=groups, por_senal=signal_summary, ventanas_no_onehot=hazards)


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
    ptime, p = waveform(f'CMP4_pre_tran_{XSCHEM_BATCH:02d}.tsv', INPUTS, CMP_SIGNALS)
    xtime, x = waveform('TB_CMP4_tran.tsv', INPUTS, CMP_SIGNALS)
    assert len(ptime) == len(xtime), (len(ptime),len(xtime))
    dt = max(abs(a-b) for a,b in zip(ptime,xtime))
    dv = {k:max(abs(a-b) for a,b in zip(p[k],x[k])) for k in p}
    return dict(muestras=len(ptime), dt_max_ps=dt, dv_max_V=dv,
                valido=dt < 1e-4 and max(dv.values()) < 1e-5)


def compare_metrics():
    def read(mode):
        with open(f'CMP4_{mode}_medidas.csv') as stream:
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
        tr = transient('CMP4_pre')
        xsch = transient('TB_CMP4')
        cmp = compare_bench()
        result = dict(dc=dc,transitorio=tr,banco_xschem=xsch,comparacion_xschem=cmp)
        save_json('resultados_pre.json',result)
        print('PRE',dc['validos'],tr['validos'],'XSCHEM',xsch['validos'],cmp)
        assert dc['validos']==256 and tr['validos']==tr['casos']==80
        assert xsch['validos']==xsch['casos']==10 and cmp['valido']
    else:
        dc = validate_dc(mode)
        tr = transient('CMP4_post')
        compare_metrics()
        save_json('resultados_post.json',dict(dc=dc,transitorio=tr))
        print('POST',dc['validos'],tr['validos'],tr['fallos'])
        assert dc['validos']==256 and tr['validos']==tr['casos']==80


if __name__ == '__main__':
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('mode', choices=('pre','post'))
    main(ap.parse_args().mode)
