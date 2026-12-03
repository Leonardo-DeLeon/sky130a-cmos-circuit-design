#!/usr/bin/env bash
set -euo pipefail
export PDK_ROOT=/usr/local/share/pdk PDK=sky130A OMP_NUM_THREADS=1 OMP_THREAD_LIMIT=1
base=$(cd "$(dirname "$0")/.." && pwd)
scripts=$base/scripts
cd "$base"
run="$(date -u +%Y%m%dT%H%M%SZ)_${1:-reproduccion}"
mkdir "$run"
printf '%s\n' "$PWD/$run"
exec > "$run/flujo.log" 2>&1
set -x
date -u +%FT%TZ
bash "$scripts/netlist.sh" "$run"
mkdir "$run/banco_xschem"
(
    cd "$run/banco_xschem"
    /usr/local/bin/ngspice -n -b ../TB_DFF_MS.spice > ngspice.log 2>&1
    test -s ondas.tsv
)
python3 -B "$scripts/sim.py" "$run" pre --workers 10
python3 -B "$scripts/evaluate.py" "$run" pre
bash "$scripts/physical.sh" "$run"
python3 -B "$scripts/rc_check.py" "$run/fisico"
python3 -B "$scripts/sim.py" "$run" post --workers 12
python3 -B "$scripts/evaluate.py" "$run" post
python3 -B "$scripts/dc.py" "$run"
bash "$scripts/close.sh" "$run"
date -u +%FT%TZ
