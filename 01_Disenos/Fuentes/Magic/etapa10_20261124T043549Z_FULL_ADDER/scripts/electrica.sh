#!/usr/bin/env bash
set -eu
export PDK_ROOT=/usr/local/share/pdk PDK=sky130A
scripts=$(cd "$(dirname "$0")" && pwd)
cd "$1"
phase=$2
source=FULL_ADDER.spice
if [[ $phase == post ]]; then source=FULL_ADDER_parasitos.spice; fi
python3 -B "$scripts/banco.py" "$phase" "$source"
for kind in dc tran; do
    deck=FA_${phase}_$kind
    if /usr/local/bin/ngspice -n -b "$deck.spice" > "$deck.log" 2>&1; then code=0; else code=$?; fi
    printf 'Ngspice %s exit=%s\n' "$deck" "$code" | tee -a codigos.txt
    test "$code" -eq 0
    test -s "$deck.tsv"
done
