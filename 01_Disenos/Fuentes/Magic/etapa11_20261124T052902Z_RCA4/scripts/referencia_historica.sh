#!/usr/bin/env bash
set -euo pipefail
export PDK_ROOT=/usr/local/share/pdk PDK=sky130A
export OMP_THREAD_LIMIT=1 OMP_NUM_THREADS=1
scripts=$(cd "$(dirname "$0")" && pwd)
cd "$1"
archive=$2
exec > referencia_flujo.log 2>&1
set -x
date -u +%FT%TZ
for phase in pre post; do
    cp "$archive/FA_${phase}_tran.spice" "$archive/FA_$phase.inc" .
    cp "$archive/${phase}_glitches.csv" "historico_${phase}_glitches.csv"
done
cp "$archive/estimulos.csv" .
sha256sum *.spice *.inc *.csv > SHA256_ENTRADAS.txt
run_phase() {
    local phase=$1 code=0 log=FA_${1}_tran_ngspice.log
    /usr/local/bin/ngspice -n -b "FA_${phase}_tran.spice" > "$log" 2>&1 || code=$?
    printf 'Ngspice FA histórico %s exit=%s\n' "$phase" "$code" > "$phase.codigo.txt"
    test "$code" -eq 0
    test -s "FA_${phase}_tran.tsv"
    if grep -qiE 'simulation\(s\) aborted|timestep too small|^error' "$log"; then return 1; fi
}
run_phase pre &
process_pre=$!
run_phase post &
process_post=$!
wait "$process_pre"
wait "$process_post"
python3 -B "$scripts/referencia_historica.py" > referencia_evaluacion.log 2>&1
date -u +%FT%TZ
