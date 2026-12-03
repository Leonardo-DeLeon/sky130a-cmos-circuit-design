"""Mide pulsos internos y excursiones analógicas durante la retención."""
from pathlib import Path
import json
import sys

from bench import PRE, RISES, BITS, STOP, VDD
from evaluate import WINDOW, Wave, io, phases as gate_gap, probes, write_csv


def simultaneous(wave, keys, threshold):
    edges=sorted((t,index,value) for index,key in enumerate(keys)
                 for t,value in wave.cross(key,threshold))
    states=[wave.v[key][0]>=threshold for key in keys]
    high_start=0 if all(states) else None
    durations=[]
    for t,index,value in edges:
        states[index]=value
        if all(states) and high_start is None:
            high_start=t
        elif not all(states) and high_start is not None:
            durations.append((high_start,t))
            high_start=None
    if high_start is not None:
        durations.append((high_start,wave.t[-1]))
    return durations


def analyze(run):
    glitch_rows=[]
    overlaps=[]
    command_gaps=[]
    for mode in ("direct","pre","post"):
        root=run/mode
        if not root.is_dir():
            continue
        nodes=json.loads((run/"fisico/sondas_rc.json").read_text()) if mode=="post" else PRE
        wave=Wave(root/"functional/ondas.tsv.gz")
        names=dict(io("c00"),**probes(mode,"c00",nodes))
        series={"enable":("em","es"),"master_SR":("sm","rm"),"slave_SR":("ss","rs")}
        for name,points in series.items():
            for threshold in (.54,.90):
                for start,end in simultaneous(wave,[names[p] for p in points],threshold):
                    overlaps.append(dict(mode=mode,pair=name,threshold_v=threshold,start_ns=start,
                                       end_ns=end,width_ns=end-start))
        wave.v["master_command"]=tuple(max(a,b) for a,b in zip(wave.v[names["sm"]],wave.v[names["rm"]]))
        wave.v["slave_command"]=tuple(max(a,b) for a,b in zip(wave.v[names["ss"]],wave.v[names["rs"]]))
        commands=dict(em="master_command",es="slave_command")
        for instant,direction in wave.cross(names["clk"]):
            command_gaps.append(dict(mode=mode,clock_ns=instant,direction=direction,
                                     **gate_gap(wave,commands,instant,direction,.54)))
        for i,(rise,captured) in enumerate(zip(RISES,BITS)):
            end=RISES[i+1]-.10 if i+1<len(RISES) else STOP
            window=wave.slice(rise+WINDOW,end)
            for net,bit in (("q",captured),("qb",1-captured)):
                voltage=wave.v[names[net]]
                peak=max(range(window.start,window.stop),key=lambda k:abs(voltage[k]-bit*VDD))
                glitch_rows.append(dict(mode=mode,net=net,cycle=i+1,t_peak_ns=wave.t[peak],
                                        voltage_at_peak_v=voltage[peak],delta_v=abs(voltage[peak]-bit*VDD),
                                        crossed_mid=bool(wave.cross(names[net],start=rise+WINDOW,end=end))))
    write_csv(run/"pulsos_simultaneos.csv",overlaps)
    write_csv(run/"fases_en_latches.csv",command_gaps)
    write_csv(run/"excursiones_retencion.csv",glitch_rows)


if __name__=="__main__":
    analyze(Path(sys.argv[1]))
