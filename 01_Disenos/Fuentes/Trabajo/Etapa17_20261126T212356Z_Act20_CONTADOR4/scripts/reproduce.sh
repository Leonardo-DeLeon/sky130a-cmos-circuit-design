#!/usr/bin/env bash
set -euo pipefail
export PDK_ROOT=/usr/local/share/pdk PDK=sky130A OMP_NUM_THREADS=1 OMP_THREAD_LIMIT=1
project=$(cd "$(dirname "$0")/.." && pwd)
cd "$project"
if test -s SHA256_ENTRADAS.txt; then
    sha256sum --quiet -c SHA256_ENTRADAS.txt
fi
run="$project/$(date -u +%Y%m%dT%H%M%SZ)_reproduccion"
mkdir "$run"
printf '%s\n' "$run"
bash scripts/netlist.sh "$run"
python3 -B scripts/essential.py "$run" pre
bash scripts/physical.sh "$run"
python3 -B scripts/rc_check.py "$run/fisico" | tee "$run/fisico/cotejo_rc.log"
python3 -B scripts/essential.py "$run" post
bash scripts/close.sh "$run"
printf 'Reproducción eléctrica y física Linux en %s\n' "$run"
