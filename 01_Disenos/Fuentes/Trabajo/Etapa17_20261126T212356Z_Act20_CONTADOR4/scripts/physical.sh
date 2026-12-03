#!/usr/bin/env bash
set -euo pipefail
export PDK_ROOT=/usr/local/share/pdk PDK=sky130A
scripts=$(cd "$(dirname "$0")" && pwd)
cd "$1"
run=$PWD
mkdir fisico
cd fisico
rcfile=$PDK_ROOT/$PDK/libs.tech/magic/sky130A.magicrc
magic_run() {
    local tcl=$1 log=$2 code=0
    /usr/local/bin/magic -dnull -noconsole -rcfile "$rcfile" "$tcl" > "$log" 2>&1 || code=$?
    printf 'Magic %s exit=%s\n' "$log" "$code" >> "$run/codigos.txt"
    return "$code"
}
python3 -B "$scripts/layout.py"
magic_run generar.tcl generar.log
test -s CONTADOR4.mag
magic_run "$scripts/drc.tcl" drc.log
for cell in INV NOR2_COMPACT AND2_COMPACT LATCH_SR LATCH_D DFF_MS OR2 JK_FF CONTADOR4; do
    grep -Fx "DRC_COUNT $cell 0" drc.log
done
magic_run "$scripts/extraer_lvs.tcl" extraer_lvs.log
test -s CONTADOR4_lvs.spice
mkdir rc
cp ./*.mag rc/
cd rc
magic_run "$scripts/extraer_rc.tcl" extraer_rc.log
test -s CONTADOR4_RC.spice
cp CONTADOR4_RC.spice ..
