#!/usr/bin/env bash
set -eu
export PDK_ROOT=${PDK_ROOT:-/usr/local/share/pdk} PDK=${PDK:-sky130A}
scripts=$(cd "$(dirname "$0")" && pwd)
cd "$1"
phase=$2
src=DEC38.spice
if [[ $phase == post ]]; then src=DEC38_parasitos.spice; fi
"${SKY130_PYTHON:-python3}" -B "$scripts/banco.py" "$phase" "$src"
for kind in dc tran; do
    deck=DEC38_${phase}_${kind}
    if "${SKY130_NGSPICE:-ngspice}" -n -b "$deck.spice" > "$deck.log" 2>&1; then code=0; else code=$?; fi
    printf 'Ngspice %s exit=%s\n' "$deck" "$code" | tee -a codigos.txt
    test "$code" -eq 0
    test -s "$deck.tsv"
done
