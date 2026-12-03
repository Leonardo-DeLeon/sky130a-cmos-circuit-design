"""Compara pre/post y coteja los resultados de una corrida independiente."""
from pathlib import Path
import json
import struct
import sys

from evaluate import Wave, write_csv


def load(run,mode):
    return json.loads((run/mode/"resultados.json").read_text())


def write_comparison(run):
    pre,post = (load(run,mode) for mode in ("pre","post"))
    timing = []
    for first,second in zip(pre["functional"]["capture"],post["functional"]["capture"]):
        assert first["cycle"]==second["cycle"] and first["expected"]==second["expected"]
        for key in ("clk_to_q_ns","clk_to_qbar_ns","settle_ns","slave_sr_delay_ns"):
            before,after = first.get(key),second.get(key)
            if before is not None and after is not None:
                timing.append(dict(cycle=first["cycle"],captured=first["expected"],metric=key,
                                   pre=before,post=after,difference_ns=after-before))
    write_csv(run/"comparacion_temporal.csv",timing)
    limits=[]
    for first,second in zip(pre["limits"],post["limits"]):
        assert (first["suite"],first["bit"])==(second["suite"],second["bit"])
        limits.append(dict(suite=first["suite"],captured=first["bit"],
                           tested_min_ns=first["tested_min_ns"],tested_max_ns=first["tested_max_ns"],
                           pre_fail_ns=first["fail_ns"],pre_pass_ns=first["pass_ns"],
                           post_fail_ns=second["fail_ns"],post_pass_ns=second["pass_ns"],
                           delta_pass_ns=second["pass_ns"]-first["pass_ns"],
                           nonmonotone_pre=first["nonmonotone"],nonmonotone_post=second["nonmonotone"]))
    write_csv(run/"comparacion_barridos.csv",limits)


def gds_without_timestamps(path):
    raw = path.read_bytes()
    index = 0
    while index < len(raw):
        length,record_type,data_type=struct.unpack_from(">HBB",raw,index)
        assert length>=4 and index+length<=len(raw)
        if record_type not in (1,5):  # BGNLIB y BGNSTR contienen fechas.
            yield raw[index:index+length]
        index += length
    assert index == len(raw)


def rc_parts(path):
    fixed, capacitors = [], {}
    for line in path.read_text().splitlines():
        if line.startswith("C"):
            _,a,b,value = line.split()
            pair = tuple(sorted((a,b)))
            cap_ff = float(value[:-1]) if value.endswith("f") else float(value)*1e15
            capacitors[pair] = capacitors.get(pair,0.0)+cap_ff
        else:
            fixed.append(" ".join(line.split()[1:]) if line.startswith(("X","R")) else line)
    return sorted(fixed), capacitors


def compare_rc(first,second):
    a,ca = rc_parts(first)
    b,cb = rc_parts(second)
    assert a==b and ca.keys()==cb.keys()
    max_abs=max(abs(ca[pair]-cb[pair]) for pair in ca)
    assert max_abs <= 2e-5, max_abs
    return max_abs


def netlist_text(path):
    return "\n".join(line for line in path.read_text().splitlines() if not line.startswith("**"))


def compare_waveform(first,second,mode):
    pre,post=(Wave(run/mode/"functional/ondas.tsv.gz") for run in (first,second))
    assert pre.v.keys()==post.v.keys()
    # Los pasos adaptativos pueden diferir tras el punto de operación.
    # Se cotejan las muestras de pre contra una interpolación de post.
    index=0
    max_delta={key:0.0 for key in pre.v}
    for i,t in enumerate(pre.t):
        if t<25:
            continue
        while index+1 < len(post.t)-1 and post.t[index+1]<t:
            index+=1
        weight=(t-post.t[index])/(post.t[index+1]-post.t[index])
        for key,data in post.v.items():
            delta = abs(data[index]+weight*(data[index+1]-data[index])-pre.v[key][i])
            max_delta[key]=max(max_delta[key],delta)
    return max_delta


def compare_reproduction(first,second):
    first_phys,second_phys=(run/"fisico" for run in (first,second))
    assert netlist_text(first/"DFF_MS.spice")==netlist_text(second/"DFF_MS.spice")
    assert netlist_text(first_phys/"DFF_MS_lvs.spice")==netlist_text(second_phys/"DFF_MS_lvs.spice")
    assert list(gds_without_timestamps(first_phys/"DFF_MS.gds"))==list(gds_without_timestamps(second_phys/"DFF_MS.gds"))
    max_cap_delta=compare_rc(first_phys/"DFF_MS_RC.spice",second_phys/"DFF_MS_RC.spice")
    out=dict(identical_gds_except_dates=True, identical_reference_and_lvs=True,
             identical_rc_topology=True, max_capacitance_difference_ff=max_cap_delta, analyses={})
    for mode in ("pre","post"):
        a,b=(load(run,mode) for run in (first,second))
        assert a["functional"]["pass_"] and b["functional"]["pass_"] and a["limits"]==b["limits"]
        assert [(row["direction"],row["bit"],row["offset_ns"],row["pass_"]) for row in a["race"]]==[
            (row["direction"],row["bit"],row["offset_ns"],row["pass_"]) for row in b["race"]]
        delays=[]
        for x,y in zip(a["functional"]["capture"][1:],b["functional"]["capture"][1:]):
            for key in ("clk_to_q_ns","clk_to_qbar_ns","settle_ns"):
                if x.get(key) is not None and y.get(key) is not None:
                    delays.append(abs(x[key]-y[key]))
        assert max(delays)<.020, delays
        waves=compare_waveform(first,second,mode)
        assert max(waves.values())<.025, waves
        out["analyses"][mode]=dict(max_delay_difference_ns=max(delays),waveform_difference_v=waves,
                                  equal_sweep_bounds_and_race_outcomes=True,
                                  startup_settle_ns=[result["functional"]["capture"][0]["settle_ns"] for result in (a,b)])
    (first.parent/"cotejo_reproduccion.json").write_text(json.dumps(out,indent=2)+"\n")
    print(out)


if __name__=="__main__":
    first=Path(sys.argv[1])
    write_comparison(first)
    if len(sys.argv)>2:
        other=Path(sys.argv[2])
        write_comparison(other)
        compare_reproduction(first,other)
