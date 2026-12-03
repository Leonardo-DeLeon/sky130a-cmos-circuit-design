#!/usr/bin/env bash
set -euo pipefail
export PDK_ROOT=/usr/local/share/pdk PDK=sky130A OMP_NUM_THREADS=1 OMP_THREAD_LIMIT=1
project=$(cd "$(dirname "$0")/.." && pwd)
cd "$1"
exec > post_flujo.log 2>&1
set -x
date -u +%FT%TZ
python3 -B "$project/scripts/bancos.py" post
mkdir post
cd post
simulate() {
    local stage=$1 deck=$2 log=$3 wave=$4 code=0
    /usr/local/bin/ngspice -n -b "../$deck" > "$log" 2>&1 || code=$?
    printf 'Ngspice %s exit=%s\n' "$stage" "$code" >> ../codigos.txt
    test "$code" -eq 0
    test -s "$wave"
    ! grep -qiE 'simulation\(s\) aborted|timestep too small|^error' "$log"
}
simulate post TB_LATCH_SR_post.spice ngspice.log ondas.tsv
simulate 'DC post' DC_post.spice dc.log dc.tsv
cd ..
python3 -B "$project/scripts/evaluar.py" post
