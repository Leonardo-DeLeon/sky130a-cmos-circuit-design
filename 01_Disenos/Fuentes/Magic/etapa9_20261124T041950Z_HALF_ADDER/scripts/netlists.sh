#!/usr/bin/env bash
set -eu
export PDK_ROOT=/usr/local/share/pdk PDK=sky130A
scripts=$(cd "$(dirname "$0")" && pwd)
project=$(dirname "$scripts")
cd "$1"
for cell in HALF_ADDER TB_HALF_ADDER; do
    subckt=0
    if [[ $cell == HALF_ADDER ]]; then subckt=1; fi
    if env -u DISPLAY /usr/local/bin/xschem -x -n -s -q --rcfile "$project/diseno/xschemrc" \
        --tcl "set top_is_subckt $subckt" -o "$PWD" "$project/diseno/$cell.sch" > "${cell}_xschem.log" 2>&1; then
        code=0
    else
        code=$?
    fi
    printf 'Xschem %s exit=%s\n' "$cell" "$code" | tee -a codigos.txt
    test "$code" -eq 0
    test -s "$cell.spice"
done
