#!/usr/bin/env bash
set -euo pipefail
export PDK_ROOT=/usr/local/share/pdk PDK=sky130A TOP_CELL=RCA4
export OMP_THREAD_LIMIT=1 OMP_NUM_THREADS=1
scripts=$(cd "$(dirname "$0")" && pwd)
cd "$1"
run=$PWD
exec > post_flujo.log 2>&1
set -x
date -u +%FT%TZ
rcfile=$PDK_ROOT/$PDK/libs.tech/magic/sky130A.magicrc
magic_batch() {
    local stage=$1 command=$2 code=0
    /usr/local/bin/magic -dnull -noconsole -rcfile "$rcfile" "$command" > "$stage.log" 2>&1 || code=$?
    printf 'Magic %s exit=%s\n' "$stage" "$code" >> "$run/codigos.txt"
    test "$code" -eq 0
}
mkdir fisico
cd fisico
python3 -B "$scripts/fisico.py"
magic_batch generar generar.tcl
for cell in AND2_COMPACT XOR2_CMOS HALF_ADDER OR2 FULL_ADDER; do
    cmp "$cell.mag" "$scripts/../layout_fuente/$cell.mag"
done
magic_batch drc "$scripts/drc.tcl"
for cell in AND2_COMPACT XOR2_CMOS HALF_ADDER OR2 FULL_ADDER RCA4; do
    grep -Fx "DRC_COUNT $cell 0" drc.log
done
magic_batch extraer_lvs "$scripts/extraer_lvs.tcl"
test -s RCA4_lvs.spice
mkdir rc
cp -- *.mag rc/
cd rc
magic_batch extraer_rc "$scripts/extraer_rc.tcl"
test -s RCA4_RC.spice
cp RCA4_RC.spice "$run/RCA4_parasitos.spice"
cd "$run"
python3 -B "$scripts/banco.py" post RCA4_parasitos.spice
run_bench() {
    local bench=$1 code=0 log="${1}_ngspice.log"
    /usr/local/bin/ngspice -n -b "$bench.spice" > "$log" 2>&1 || code=$?
    printf 'Ngspice %s exit=%s\n' "$bench" "$code" > "$bench.codigo.txt"
    test "$code" -eq 0 || return 1
    test -s "$bench.tsv" || return 1
    if grep -qiE 'simulation\(s\) aborted|timestep too small|^error' "$log"; then return 1; fi
}
benches=(RCA4_post_dc RCA4_post_tran_{00,01,02,03})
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
