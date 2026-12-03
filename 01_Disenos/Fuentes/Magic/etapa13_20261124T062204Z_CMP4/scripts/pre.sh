#!/usr/bin/env bash
set -euo pipefail
export PDK_ROOT=/usr/local/share/pdk PDK=sky130A
export OMP_THREAD_LIMIT=1 OMP_NUM_THREADS=1
scripts=$(cd "$(dirname "$0")" && pwd)
project=$(dirname "$scripts")
cd "$1"
exec > pre_flujo.log 2>&1
set -x
date -u +%FT%TZ
env -u DISPLAY /usr/local/bin/xschem -x -v
/usr/local/bin/ngspice -v
for cell in CMP4 TB_CMP4; do
    subckt=0
    if [[ $cell == CMP4 ]]; then subckt=1; fi
    rc=0
    env -u DISPLAY /usr/local/bin/xschem -x -n -s -q --rcfile "$project/diseno/xschemrc" \
        --tcl "set top_is_subckt $subckt" -o "$PWD" "$project/diseno/$cell.sch" > "${cell}_xschem.log" 2>&1 || rc=$?
    printf 'Xschem %s exit=%s\n' "$cell" "$rc" >> codigos.txt
    test "$rc" -eq 0
    test -s "$cell.spice"
done
python3 -B "$scripts/banco.py" pre CMP4.spice
run_bench() {
    local bench=$1 code=0 log="${1}_ngspice.log" wave=$1
    /usr/local/bin/ngspice -n -b "$bench.spice" > "$log" 2>&1 || code=$?
    printf 'Ngspice %s exit=%s\n' "$bench" "$code" > "$bench.codigo.txt"
    test "$code" -eq 0 || return 1
    if [[ $bench == TB_CMP4 ]]; then wave=TB_CMP4_tran; fi
    test -s "$wave.tsv" || return 1
    if grep -qiE 'simulation\(s\) aborted|timestep too small|^error' "$log"; then return 1; fi
}
benches=(CMP4_pre_dc CMP4_pre_tran_{00,01,02,03,04,05,06,07} TB_CMP4)
pids=()
failed=0
for bench in "${benches[@]}"; do
    run_bench "$bench" &
    pids+=("$!")
done
for i in "${!pids[@]}"; do
    wait "${pids[$i]}" || failed=1
    cat "${benches[$i]}.codigo.txt" >> codigos.txt
done
test "$failed" -eq 0
date -u +%FT%TZ
