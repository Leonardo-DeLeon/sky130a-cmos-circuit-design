#!/usr/bin/env bash
set -euo pipefail
export PDK_ROOT=/usr/local/share/pdk PDK=sky130A
project=$(cd "$(dirname "$0")/.." && pwd)
cd "$project"
run="$project/$(date -u +%Y%m%dT%H%M%SZ)_reproduccion"
mkdir "$run"
printf '%s\n' "$run"
workers=${1:-5}
bash scripts/netlist.sh "$run"
(
    python3 -B scripts/sim.py "$run" pre timing --workers "$workers" --fast-timing &&
    python3 -B scripts/evaluate.py "$run" pre timing --fast-timing
) > "$run/pre_temporizacion.log" 2>&1 &
pre_timing=$!
python3 -B scripts/sim.py "$run" pre functional --workers 2 > "$run/pre_funcional.log" 2>&1
python3 -B scripts/evaluate.py "$run" pre functional
python3 -B scripts/dc.py "$run" pre > "$run/pre_dc.log" 2>&1
(
    python3 -B scripts/feedback.py "$run" pre
) > "$run/pre_realimentacion.log" 2>&1 &
pre_feedback=$!
bash scripts/physical.sh "$run"
python3 -B scripts/rc_check.py "$run/fisico" | tee "$run/fisico/cotejo_rc.log"
python3 -B scripts/dc.py "$run" post > "$run/post_dc.log" 2>&1
(
    python3 -B scripts/feedback.py "$run" post
) > "$run/post_realimentacion.log" 2>&1 &
post_feedback=$!
python3 -B scripts/sim.py "$run" post all --workers "$workers" --fast-timing > "$run/post_simulacion.log" 2>&1
python3 -B scripts/evaluate.py "$run" post all --fast-timing
wait "$pre_timing"
wait "$pre_feedback"
wait "$post_feedback"
python3 -B scripts/evaluate.py "$run" pre all --fast-timing
bash scripts/close.sh "$run"
bash scripts/provenance.sh "$run"
printf 'Flujo Linux reproducido en %s\n' "$run"
