"""Mediciones por cruce interpolado de las formas guardadas por Ngspice."""
from pathlib import Path
import re

import numpy as np

INTEGRATE = getattr(np, "trapezoid", None) or np.trapz


def raw(path):
    header, binary = Path(path).read_bytes().split(b"Binary:\n", 1)
    names = re.findall(rb"^\s+\d+\s+(\S+)\s+\S+\s*$", header, re.M)
    assert b"Flags: real" in header and names
    count = int(re.search(rb"No\. Points:\s*(\d+)", header)[1])
    values = np.frombuffer(binary, dtype="=f8").reshape(count, len(names))
    assert np.isfinite(values).all()
    return {name.decode().lower(): values[:, i] for i, name in enumerate(names)}


def crossings(t, v, threshold, up=True):
    y = v if up else -v
    h = threshold if up else -threshold
    idx = np.flatnonzero((y[:-1] < h) & (y[1:] >= h))
    return t[idx] + (t[idx + 1] - t[idx]) * (h - y[idx]) / (y[idx + 1] - y[idx])


def band(t, v, a, b):
    mask = (t > a) & (t < b)
    x = np.r_[a, t[mask], b]
    return x, np.r_[np.interp(a, t, v), v[mask], np.interp(b, t, v)]


def events(t, v, vdd):
    return {level: {up: crossings(t, v, vdd * level, up) for up in (True, False)}
            for level in (0.1, 0.5, 0.9)}


def following(source, target, delay_limit):
    where = np.searchsorted(target, source, side="right")
    result = target[where[where < target.size]] - source[where < target.size]
    return result[(result > 0) & (result < delay_limit)]


def slew(edge, up, a, b, limit):
    mids = edge[0.5][up]
    mids = mids[(mids > a) & (mids < b)]
    begins = edge[0.1 if up else 0.9][up]
    ends = edge[0.9 if up else 0.1][up]
    i = np.searchsorted(begins, mids, side="left") - 1
    j = np.searchsorted(ends, mids, side="right")
    good = (i >= 0) & (j < len(ends))
    t1, t2 = begins[i[good]], ends[j[good]]
    return np.c_[t1[(t2-t1) < limit], t2[(t2-t1) < limit]]


def avg(x, unit=1):
    return float(np.mean(x) * unit) if len(x) else None


def delays(i, o, a, b, half_period):
    both = []
    for output_up in (True, False):
        src = i[0.5][not output_up]
        src = src[(src >= a) & (src < b - half_period)]
        both.append(following(src, o[0.5][output_up], half_period))
    plh, phl = (avg(d, 1e12) for d in both)
    return dict(tPLH_ps=plh, tPHL_ps=phl, tpd_ps=(plh+phl)/2 if plh is not None and phl is not None else None,
                n_PLH=len(both[0]), n_PHL=len(both[1]))


def stable_start(t, voltage, rises, vdd, ready, period):
    """Cinco ciclos completos consecutivos con ambas excursiones y periodo a ±2 %."""
    streak = 0
    for k, (a, b) in enumerate(zip(rises[:-1], rises[1:])):
        if a < ready or abs((b-a) / period - 1) > .02:
            streak = 0
            continue
        _, samples = band(t, voltage, a, b)
        if samples.max() < .9*vdd or samples.min() > .1*vdd:
            streak = 0
            continue
        streak += 1
        if streak == 5:
            return float(rises[k-4]*1e9)
    return None


def waveform_stats(t, v, e, a, b, period):
    rr = e[0.5][True]
    span = band(t, v, a, b)[1]
    idx = (rr[:-1] >= a) & (rr[1:] <= b)
    starts, ends = rr[:-1][idx], rr[1:][idx]
    falls = e[0.5][False]
    j = np.searchsorted(falls, starts, side="right")
    keep = j < len(falls)
    falls = falls[j[keep]]
    starts, ends = starts[keep], ends[keep]
    found = falls < ends
    duty = ((falls-starts)/(ends-starts))[found]
    rise = slew(e, True, a, b, .8*period)
    fall = slew(e, False, a, b, .8*period)
    low, high = float(span.min()), float(span.max())
    return dict(Vmin_V=low, Vmax_V=high, Vpp_V=high-low, duty_pct=avg(duty, 100),
                tr_ps=avg(rise[:,1]-rise[:,0], 1e12), tf_ps=avg(fall[:,1]-fall[:,0], 1e12),
                cruces_subida=len(starts), ciclos_duty=len(duty), n_tr=len(rise), n_tf=len(fall))


def ring(path, signals, vdd, ready, drivers=()):
    data = raw(path)
    t = data["time"]
    assert len(t) > 500 and t[-1] >= 54.99e-9 and np.all(np.diff(t) > 0)
    nodes = {k: data["v(" + name + ")"] for k, name in signals.items()}
    loop = [k for k in nodes if re.fullmatch(r"N[1-7]", k)]
    observe = loop[-1]
    edge = {k: events(t, v, vdd) for k, v in nodes.items()}
    rises = edge[observe][0.5][True]
    late = rises[rises >= .6*t[-1]]
    init = [dict(t_ns=float(value*1e9), v=float(np.interp(value,t,nodes[observe])))
            for value in (0., ready, min(ready+20e-12,t[-1]))]
    if len(late) < 13:
        stats = waveform_stats(t, nodes[observe], edge[observe], .6*t[-1], t[-1], t[-1])
        return dict(oscilacion_sostenida=False, cruces_observados=len(rises), N5_o_ultimo=stats, inicial=init), [], []
    periods = np.diff(late)
    period = float(periods.mean())
    a, b = float(late[0]), float(late[-1])
    stat = {k: waveform_stats(t, v, edge[k], a, b, period) for k, v in nodes.items()}
    starts = stable_start(t, nodes[observe], rises, vdd, ready, period)
    clock, power = band(t, -data["v(vdd)"]*data["i(vvdd)"], a, b)
    _, current = band(t, -data["i(vvdd)"], a, b)
    watts = float(INTEGRATE(power, clock)/(b-a))
    amps = float(INTEGRATE(current, clock)/(b-a))
    pairs = list(zip(loop[-1:]+loop[:-1], loop)) + list(drivers)
    timing = [dict(entrada=i, salida=o, **delays(edge[i], edge[o], a, b, .58*period)) for i,o in pairs]
    loop_timing = timing[:len(loop)]
    assert all(row["tpd_ps"] is not None for row in loop_timing), loop_timing
    sum_t = sum(2*row["tpd_ps"] for row in loop_timing)
    deviation = float(periods.std(ddof=1)/period*100)
    prev = rises[(rises >= .40*t[-1]) & (rises <= a)]
    split = abs(float(np.diff(prev).mean()/period-1))*100 if len(prev)>2 else None
    sustained = bool(deviation <= .5 and split is not None and split <= .5
                     and all(stat[k]["Vmax_V"] >= .9*vdd and stat[k]["Vmin_V"] <= .1*vdd for k in loop))
    report = dict(oscilacion_sostenida=sustained, frecuencia_MHz=1e-6/period, periodo_ps=period*1e12,
                  periodo_min_ps=float(periods.min()*1e12), periodo_max_ps=float(periods.max()*1e12),
                  periodo_sigma_ps=float(periods.std(ddof=1)*1e12), periodo_sigma_pct=deviation,
                  deriva_entre_ventanas_pct=split, ciclos=len(periods), inicio_ventana_ns=a*1e9,
                  fin_ventana_ns=b*1e9, estable_desde_ns=starts, evento_fin_ns=ready*1e9,
                  establecimiento_tras_evento_ns=starts-ready*1e9 if starts is not None else None,
                  Vout_util=stat["OUT"]["tr_ps"] is not None and stat["OUT"]["tf_ps"] is not None,
                  corriente_uA=amps*1e6, potencia_uW=watts*1e6, energia_fJ=watts*period*1e15,
                  tpd_etapas_ps=sum_t/(2*len(loop)), suma_tPLH_tPHL_ps=sum_t,
                  error_suma_periodo_pct=(sum_t/(period*1e12)-1)*100, señales=stat, inicial=init)
    return report, timing, [dict(numero=i+1, inicio_ns=float(x*1e9), periodo_ps=float(p*1e12))
                            for i,(x,p) in enumerate(zip(late,periods))]


def inverter(path, vdd):
    data = raw(path)
    t, vin, out = (data[k] for k in ("time","v(vin)","v(vdrv)"))
    iev, oev = events(t, vin, vdd), events(t, out, vdd)
    a, b = 5e-9, 13.8e-9
    answer = delays(iev, oev, a, b, .6e-9)
    for up, name in ((True,"subida"), (False,"bajada")):
        ends = slew(oev, up, a, b, .6e-9)
        charges = []
        for start, end in ends:
            x, y = band(t, data["i(vq)"], start, end)
            charges.append(float(INTEGRATE(y, x)))
        answer[name+"_ps"] = avg(ends[:,1]-ends[:,0],1e12)
        answer["Q_"+name+"_aC"] = avg(charges,1e18)
        answer["Cef_"+name+"_fF"] = abs(avg(charges,1e15))/(.8*vdd)
    row = waveform_stats(t, vin, iev, a,b,2.4e-9)
    answer.update(entrada_tr_ps=row["tr_ps"],entrada_tf_ps=row["tf_ps"])
    return answer


def dc(path):
    data = raw(path)
    x, y = data["v(vin)"], data["v(vdrv)"]
    idx = np.flatnonzero((y[:-1] >= x[:-1]) & (y[1:] < x[1:]))
    assert len(idx) == 1
    i = idx[0]
    gain = np.gradient(y,x)
    vm = x[i] + (x[i+1]-x[i])*(y[i]-x[i])/((y[i]-x[i])-(y[i+1]-x[i+1]))
    return dict(VM_V=float(vm), ganancia_VM_V_V=float(np.interp(vm,x,gain)),
                pendiente_mas_negativa=float(min(gain)), Vout_bajo_V=float(y[-1]), Vout_alto_V=float(y[0]))
