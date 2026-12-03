#!/usr/bin/env bash
set -euo pipefail
export PDK_ROOT=/usr/local/share/pdk PDK=sky130A OMP_THREAD_LIMIT=1 OMP_NUM_THREADS=1
scripts=$(cd "$(dirname "$0")" && pwd)
cd "$1"
exec > referencia.log 2>&1
set -x
date -u +%FT%TZ
sources="$scripts/../referencias"
cp "$sources"/{CMP2_pre.inc,CMP2_post.inc,CMP2_pre_tran_00.spice,CMP2_post_tran_00.spice,estimulos_CMP2_00.json,CMP2_pre_glitches.csv,CMP2_post_glitches.csv} .
sha256sum *.spice *.inc *.csv *.json > SHA256_ENTRADAS.txt
run_bench() {
    local deck=CMP2_${1}_tran_00 rc=0
    /usr/local/bin/ngspice -n -b "$deck.spice" > "$deck.log" 2>&1 || rc=$?
    printf 'Ngspice %s exit=%s\n' "$deck" "$rc"
    test "$rc" -eq 0
    test -s "$deck.tsv"
    if grep -qiE 'simulation\(s\) aborted|timestep too small|^error' "$deck.log"; then exit 1; fi
}
run_bench pre &
p=$!
run_bench post &
q=$!
wait "$p"
wait "$q"
python3 -B "$scripts/referencia_lt.py"
date -u +%FT%TZ
