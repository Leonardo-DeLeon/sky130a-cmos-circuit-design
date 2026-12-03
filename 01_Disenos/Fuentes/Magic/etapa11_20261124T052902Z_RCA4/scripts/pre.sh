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
for cell in RCA4 TB_RCA4; do
    subckt=0
    if [[ $cell == RCA4 ]]; then subckt=1; fi
    rc=0
    env -u DISPLAY /usr/local/bin/xschem -x -n -s -q --rcfile "$project/diseno/xschemrc" \
        --tcl "set top_is_subckt $subckt" -o "$PWD" "$project/diseno/$cell.sch" > "${cell}_xschem.log" 2>&1 || rc=$?
    printf 'Xschem %s exit=%s\n' "$cell" "$rc" >> codigos.txt
    test "$rc" -eq 0
    test -s "$cell.spice"
done
python3 -B "$scripts/banco.py" pre RCA4.spice
python3 -B "$scripts/banco.py" pre "$project/referencia_FA/FULL_ADDER.spice" --fa
python3 -B "$scripts/banco.py" post "$project/referencia_FA/FULL_ADDER_parasitos.spice" --fa
run_bench() {
    local bench=$1 code=0 log="${1}_ngspice.log" wave=$1
    /usr/local/bin/ngspice -n -b "$bench.spice" > "$log" 2>&1 || code=$?
    printf 'Ngspice %s exit=%s\n' "$bench" "$code" > "$bench.codigo.txt"
    test "$code" -eq 0 || return 1
    if [[ $bench == TB_RCA4 ]]; then wave=TB_RCA4_tran; fi
    test -s "$wave.tsv" || return 1
    if grep -qiE 'simulation\(s\) aborted|timestep too small|^error' "$log"; then return 1; fi
}
benches=(FA_pre_tran FA_post_tran RCA4_pre_dc RCA4_pre_tran_{00,01,02,03} TB_RCA4)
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
