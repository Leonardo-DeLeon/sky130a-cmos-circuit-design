#!/usr/bin/env bash
set -euo pipefail
export PDK_ROOT=/usr/local/share/pdk PDK=sky130A TOP_CELL=CMP4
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
for cell in AND2_COMPACT INV OR2 XNOR2 CMP1 CMP2; do
    cmp "$cell.mag" "$scripts/../layout_fuente/$cell.mag"
done
magic_batch drc "$scripts/drc.tcl"
for cell in AND2_COMPACT INV OR2 XNOR2 CMP1 CMP2 CMP4; do
    grep -Fx "DRC_COUNT $cell 0" drc.log
done
magic_batch extraer_lvs "$scripts/extraer_lvs.tcl"
test -s CMP4_lvs.spice
mkdir rc
cp -- *.mag rc/
cd rc
magic_batch extraer_rc "$scripts/extraer_rc.tcl"
test -s CMP4_RC.spice
cp CMP4_RC.spice "$run/CMP4_parasitos.spice"
cd "$run"
python3 -B "$scripts/banco.py" post CMP4_parasitos.spice
run_bench() {
    local bench=$1 code=0 log="${1}_ngspice.log"
    /usr/local/bin/ngspice -n -b "$bench.spice" > "$log" 2>&1 || code=$?
    printf 'Ngspice %s exit=%s\n' "$bench" "$code" > "$bench.codigo.txt"
    test "$code" -eq 0 || return 1
    test -s "$bench.tsv" || return 1
    if grep -qiE 'simulation\(s\) aborted|timestep too small|^error' "$log"; then return 1; fi
}
benches=(CMP4_post_dc CMP4_post_tran_{00,01,02,03,04,05,06,07})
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
