#!/usr/bin/env bash
set -euo pipefail
export PDK_ROOT=/usr/local/share/pdk PDK=sky130A
base=$(cd "$(dirname "$0")/.." && pwd)
cd "$1"
for cell in DFF_MS DFF_DIRECT TB_DFF_MS; do
    subckt=1
    if [[ "$cell" == TB_DFF_MS ]]; then subckt=0; fi
    code=0
    env -u DISPLAY /usr/local/bin/xschem -x -n -s -q --rcfile "$base/diseno/xschemrc" \
        --tcl "set top_is_subckt $subckt" -o "$PWD" "$base/diseno/$cell.sch" > "${cell}_xschem.log" 2>&1 || code=$?
    printf 'Xschem %s exit=%s\n' "$cell" "$code" >> codigos.txt
    test "$code" -eq 0
    test -s "$cell.spice"
done
