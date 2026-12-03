#!/usr/bin/env bash
set -eu
export PDK_ROOT=/usr/local/share/pdk PDK=sky130A
base=$(cd "$(dirname "$0")" && pwd)
cd "$1"
phase=$2
for cell in MUX2 MUX4; do
    source=$cell.spice
    if [[ $phase == post ]]; then source=${cell}_parasitos.spice; fi
    python3 -B "$base/bancos.py" "$cell" "$phase" "$source"
    for analysis in dc tran; do
        deck=${cell}_${phase}_$analysis
        if /usr/local/bin/ngspice -n -b "$deck.spice" > "$deck.log" 2>&1; then code=0; else code=$?; fi
        printf '%s ngspice exit=%s\n' "$deck" "$code" | tee -a codigos_ngspice.txt
        if [[ $code != 0 || ! -s $deck.tsv ]]; then exit 1; fi
    done
done
