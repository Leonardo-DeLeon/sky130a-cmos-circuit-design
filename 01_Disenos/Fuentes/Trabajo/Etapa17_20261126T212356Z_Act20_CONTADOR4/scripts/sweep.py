"""Malla reducida de ancho y periodo y apertura a través del pin RESET."""
import argparse
from pathlib import Path

from evaluate import Waves, evaluate, write_csv
from simulate import simulate
from stimulus import reset_aperture, timing

PULSES = ((7,7),(5,8),(4.5,4.5),(3,13),(13,3),(1,13),(13,1))
RST_OFFSETS = (-5,-3,-1.5,0,1.5)


def pulses(run, mode, grid=PULSES):
    rows = []
    for high,low in grid:
        folder = simulate(run, mode, f"pulso_{high:g}_{low:g}", timing(high,low),
                          step=.08,raw=False)
        result = evaluate(folder)
        rows.append(dict(high_ns=high,low_ns=low,period_ns=high+low,ok=result["ok"],
                         successful=result["pass_count"],checked=result["checked"],
                         first_failure=result["errors"][0][0] if result["errors"] else "",
                         path=folder.name))
        write_csv(run/mode/"barrido_pulsos.csv",rows)


def reset(run, mode, offsets=RST_OFFSETS):
    rows = []
    for release in (False,True):
        for offset in offsets:
            transition = "liberar" if release else "asertar"
            folder = simulate(run, mode, f"reset_{transition}_{offset:g}",
                              reset_aperture(offset,release),step=.08,raw=False)
            w = Waves(folder)
            observed = w.bits(86)
            target = "0001" if release else "0000"
            previous = "0000" if release else "0010"
            accepted = observed == target
            inferred_reset = int(release != accepted)
            result = evaluate(folder,aperture=inferred_reset)
            rows.append(dict(transition=transition,offset_ns=offset,capture=w.bits(86),
                             effective="nuevo" if accepted else "anterior" if observed==previous else "incorrecto",
                             clean=result["ok"],path=folder.name))
            write_csv(run/mode/"barrido_reset.csv",rows)


if __name__=="__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("run",type=Path)
    parser.add_argument("mode",choices=("pre","post"))
    parser.add_argument("scope",choices=("pulso","reset"))
    args = parser.parse_args()
    (pulses if args.scope == "pulso" else reset)(args.run.resolve(),args.mode)
