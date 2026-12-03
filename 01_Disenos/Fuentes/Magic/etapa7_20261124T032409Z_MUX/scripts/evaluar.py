"""Check levels, record delays, and compare equivalent pre/post waveforms."""
import argparse
from bisect import bisect_left
import csv
from html import escape
import json
from pathlib import Path

from bancos import EDGE_NS, PORTS, SLOT_NS, VDD, bits, expected

VLOW, VHIGH = 0.2*VDD, 0.8*VDD


def rows(path, header=False):
    with path.open() as file:
        if header:
            next(file)
        return [tuple(map(float, ln.split())) for ln in file if ln.strip()]


def table(path, labels, values):
    with path.open('w', newline='') as file:
        writer = csv.writer(file)
        writer.writerow(labels)
        writer.writerows(values)


def logic_ok(value, bit):
    return -0.05 <= value <= VLOW if bit == 0 else VHIGH <= value <= VDD+0.05


def interpolate(t, x, y):
    i = bisect_left(x, t)
    if not 0 < i < len(x):
        raise ValueError(f'Tiempo fuera del intervalo medido: {t}')
    ratio = (t - x[i-1]) / (x[i] - x[i-1])
    return y[i-1] + ratio * (y[i] - y[i-1])


def crossing(times, series, start, finish, threshold, rising):
    left = bisect_left(times, start)
    right = bisect_left(times, finish)
    for i in range(max(1, left), right):
        previous, current = series[i-1], series[i]
        if (previous < threshold <= current if rising else previous > threshold >= current):
            ratio = (threshold - previous) / (current - previous)
            time = times[i-1] + ratio*(times[i] - times[i-1])
            if time >= start:
                return time
    return None


def svg(path, cell, inputs, waveforms, start, end):
    width, left, plot_width, row_height = 1180, 100, 1040, 88
    names = (*inputs, 'Y')
    height = 106 + len(names)*row_height
    colors = {'pre': '#174c9a', 'post': '#cc3e20'}
    body = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">',
            '<rect width="100%" height="100%" fill="#fff"/>',
            '<g font-family="sans-serif" font-size="15" fill="#233246">',
            f'<text x="{left}" y="28" font-size="21">{cell} · Selección transitoria · TT · 1.8 V · 27 °C · 10 fF</text>']
    for j, phase in enumerate(waveforms):
        body.append(f'<text x="{left+135*j}" y="52" fill="{colors[phase]}">{phase}-layout</text>')
    for i, pin in enumerate(names):
        top = 76 + i*row_height
        bottom = top+64
        body.extend([f'<text x="22" y="{top+34}" font-weight="bold">{escape(pin)}</text>',
                     f'<text x="60" y="{top+7}">1.8</text>',
                     f'<text x="73" y="{bottom+5}">0</text>',
                     f'<path d="M{left} {top} h{plot_width} M{left} {bottom} h{plot_width}" stroke="#d3dce8"/>'])
        for k in range(1+round((end-start)/SLOT_NS)):
            x = left + plot_width*k*SLOT_NS/(end-start)
            body.append(f'<path d="M{x:g} {top} V{bottom}" stroke="#d3dce8"/>')
            if i == len(names)-1:
                body.append(f'<text x="{x:g}" y="{bottom+27}" text-anchor="middle">{start+k*SLOT_NS:g}</text>')
        for phase, (times, values) in waveforms.items():
            if i < len(inputs) and phase != next(iter(waveforms)):
                continue
            lo, hi = bisect_left(times, start), bisect_left(times, end)
            t = [start, *times[lo:hi], end]
            y = [interpolate(start,times,values[i]), *values[i][lo:hi], interpolate(end,times,values[i])]
            points = ' '.join(f'{left+plot_width*(tx-start)/(end-start):.2f},{bottom-64*vy/VDD:.2f}' for tx,vy in zip(t,y))
            style = ' stroke-dasharray="5 3"' if phase == 'post' and len(waveforms) > 1 else ''
            body.append(f'<polyline points="{points}" fill="none" stroke="{colors[phase]}" stroke-width="1.65"{style}/>')
    body.extend([f'<text x="{width-55}" y="{height-17}" text-anchor="end">Tiempo (ns)</text>', '</g></svg>'])
    path.write_text('\n'.join(body))


def analyze(cell, phase):
    inputs = PORTS[cell]
    base = f'{cell}_{phase}'
    static = rows(Path(f'{base}_dc.tsv'))
    if [row[0] for row in static] != list(range(2**len(inputs))):
        raise ValueError(f'{base}: falta una combinación DC o hay duplicados')
    dc = []
    for idx, *voltages, y, current in static:
        case = bits(int(idx), len(inputs))
        if any(abs(voltage - bit*VDD) > 1e-9 for voltage, bit in zip(voltages, case)):
            raise ValueError(f'{base}: estímulo DC inesperado en caso {idx}')
        selected, answer = expected(case)
        dc.append((int(idx), *case, selected, answer, y, -current, logic_ok(y, answer)))
    table(Path(f'{base}_tabla_dc.csv'), ['caso', *inputs, 'seleccion', 'esperado', 'Y_V', 'I_VDD_A', 'cumple'], dc)
    with Path(f'{cell}_estimulos.csv').open() as file:
        cases = list(csv.DictReader(file))
    wave = rows(Path(f'{base}_tran.tsv'), header=True)
    times = [row[0]*1e9 for row in wave]
    values = tuple(zip(*(row[1:-1] for row in wave)))
    y_trace = values[-1]
    samples, delays = [], []
    for i, case in enumerate(cases):
        start, sample = float(case['inicio_ns']), float(case['muestra_ns'])
        answer = int(case['esperado'])
        if any(abs(interpolate(sample, times, series) - VDD*int(case[name])) > 1e-5
               for name, series in zip(inputs, values)):
            raise ValueError(f'{base}: estímulo transitorio inesperado en caso {i}')
        y = interpolate(sample, times, y_trace)
        samples.append((i, case['serie'], sample, *(case[p] for p in inputs),
                        case['seleccion'], answer, y, logic_ok(y, answer)))
        if i == 0:
            continue
        old = cases[i-1]
        changed = [j for j, name in enumerate(inputs) if case[name] != old[name]]
        if len(changed) != 1 or old['esperado'] == case['esperado']:
            continue
        j = changed[0]
        tin = crossing(times, values[j], start, sample, VDD/2, case[inputs[j]] == '1')
        tout = crossing(times, y_trace, start, sample, VDD/2, bool(answer))
        first, last = (VLOW, VHIGH) if answer else (VHIGH, VLOW)
        tfirst = crossing(times, y_trace, start, sample, first, bool(answer))
        tlast = crossing(times, y_trace, start, sample, last, bool(answer))
        prop = (tout-tin)*1000 if tin is not None and tout is not None else None
        slew = (tlast-tfirst)*1000 if tfirst is not None and tlast is not None else None
        passes = prop is not None and slew is not None and prop >= 0 and slew >= 0
        delays.append((i, case['serie'], inputs[j], 'subida' if answer else 'bajada',
                       tin, tout, prop, slew, passes))
    table(Path(f'{base}_tabla_tran.csv'),
          ['caso','serie','t_ns',*inputs,'seleccion','esperado','Y_V','cumple'], samples)
    table(Path(f'{base}_retardos.csv'),
          ['caso','serie','entrada','flanco_Y','entrada_50_ns','salida_50_ns','tpd_ps','transicion_ps','cumple'], delays)
    all_paths = {row[2] for row in delays}
    if all_paths != set(inputs):
        raise ValueError(f'{base}: faltan retardos de {set(inputs)-all_paths}')
    result = {
        'dc': len(dc), 'dc_ok': sum(row[-1] for row in dc),
        'tran': len(samples), 'tran_ok': sum(row[-1] for row in samples),
        'retardos': len(delays), 'retardos_ok': sum(row[-1] for row in delays),
        'VOL_max_V': max(row[-3] for row in dc if row[-4] == 0),
        'VOH_min_V': min(row[-3] for row in dc if row[-4] == 1),
        'tpd_max_ps': max(row[6] for row in delays if row[6] is not None),
        'transicion_max_ps': max(row[7] for row in delays if row[7] is not None),
        'I_VDD_max_A': max(row[-2] for row in dc),
    }
    selection_start = next(float(case['inicio_ns']) for case in cases if case['serie'] == 'selector')
    plot_end = len(cases)*SLOT_NS - 0.000001
    return result, dc, samples, delays, (times, values), selection_start, plot_end


def main(phases):
    all_results = {}
    passes = True
    for cell in PORTS:
        results = {phase: analyze(cell, phase) for phase in phases}
        all_results[cell] = {phase: row[0] for phase, row in results.items()}
        for result, *_ in results.values():
            passes &= all(result[key] == result[f'{key}_ok'] for key in ('dc','tran','retardos'))
        example = next(iter(results.values()))
        svg(Path(f'{cell}_{"_".join(phases)}_selectores.svg'), cell, PORTS[cell],
            {phase: row[4] for phase, row in results.items()}, example[5], example[6])
        if len(phases) == 2:
            _, dc_pre, tran_pre, delay_pre, *_ = results['pre']
            _, dc_post, tran_post, delay_post, *_ = results['post']
            for kind, a, b, index in [('dc', dc_pre, dc_post, -3), ('tran', tran_pre, tran_post, -2)]:
                assert [row[:index] for row in a] == [row[:index] for row in b]
                table(Path(f'{cell}_comparacion_{kind}.csv'),
                      ['caso','Y_pre_V','Y_post_V','delta_V','cumple_pre','cumple_post'],
                      [(x[0], x[index], y[index], y[index]-x[index], x[-1], y[-1]) for x,y in zip(a,b)])
            assert [row[:4] for row in delay_pre] == [row[:4] for row in delay_post]
            table(Path(f'{cell}_comparacion_retardos.csv'),
                  ['caso','serie','entrada','flanco_Y','tpd_pre_ps','tpd_post_ps','delta_tpd_ps',
                   'transicion_pre_ps','transicion_post_ps','delta_transicion_ps'],
                  [(*a[:4], a[6], b[6], b[6]-a[6] if a[6] is not None and b[6] is not None else None,
                    a[7], b[7], b[7]-a[7] if a[7] is not None and b[7] is not None else None)
                   for a,b in zip(delay_pre,delay_post)])
    Path(f'resultados_{"_".join(phases)}.json').write_text(json.dumps(all_results,indent=2)+'\n')
    print(json.dumps(all_results,indent=2))
    if not passes:
        raise SystemExit(1)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--post', action='store_true')
    args = parser.parse_args()
    main(['pre', 'post'] if args.post else ['pre'])
