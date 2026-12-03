#!/usr/bin/env bash
set -euo pipefail
export PDK_ROOT=/usr/local/share/pdk PDK=sky130A OMP_NUM_THREADS=1 OMP_THREAD_LIMIT=1
project=$(cd "$(dirname "$0")/.." && pwd)
cd "$1"
exec > pre_flujo.log 2>&1
set -x
date -u +%FT%TZ
env -u DISPLAY /usr/local/bin/xschem -x -v
/usr/local/bin/ngspice -v
for cell in LATCH_SR TB_LATCH_SR; do
    subckt=0
    if [[ $cell == LATCH_SR ]]; then subckt=1; fi
    code=0
    env -u DISPLAY /usr/local/bin/xschem -x -n -s -q --rcfile "$project/diseno/xschemrc" \
        --tcl "set top_is_subckt $subckt" -o "$PWD" "$project/diseno/$cell.sch" > "${cell}_xschem.log" 2>&1 || code=$?
    printf 'Xschem %s exit=%s\n' "$cell" "$code" >> codigos.txt
    test "$code" -eq 0
    test -s "$cell.spice"
done
python3 -B "$project/scripts/bancos.py" pre
mkdir pre
cd pre
code=0
/usr/local/bin/ngspice -n -b ../TB_LATCH_SR.spice > ngspice.log 2>&1 || code=$?
printf 'Ngspice pre exit=%s\n' "$code" >> ../codigos.txt
test "$code" -eq 0
test -s ondas.tsv
! grep -qiE 'simulation\(s\) aborted|timestep too small|^error' ngspice.log
code=0
/usr/local/bin/ngspice -n -b ../DC_pre.spice > dc.log 2>&1 || code=$?
printf 'Ngspice DC pre exit=%s\n' "$code" >> ../codigos.txt
test "$code" -eq 0
test -s dc.tsv
cd ..
python3 -B "$project/scripts/evaluar.py" pre
