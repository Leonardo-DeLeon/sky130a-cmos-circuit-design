#!/usr/bin/env bash
set -euo pipefail
export PDK_ROOT=/usr/local/share/pdk PDK=sky130A
scripts=$(cd "$(dirname "$0")" && pwd)
cd "$1"
python3 -c 'import json; assert json.load(open("post/nominal/resultado.json"))["ok"]'
code=0
/usr/local/bin/netgen -batch lvs 'fisico/CONTADOR4_lvs.spice CONTADOR4' 'CONTADOR4.spice CONTADOR4' \
    "$PDK_ROOT/$PDK/libs.tech/netgen/sky130A_setup.tcl" CONTADOR4_lvs.out > netgen.log 2>&1 || code=$?
printf 'Netgen LVS exit=%s\n' "$code" >> codigos.txt
test "$code" -eq 0
grep -F 'Circuits match uniquely.' CONTADOR4_lvs.out
! grep -Ei 'do not match|property errors were found|failed|mismatch' CONTADOR4_lvs.out
cd fisico
code=0
/usr/local/bin/magic -dnull -noconsole -rcfile "$PDK_ROOT/$PDK/libs.tech/magic/sky130A.magicrc" \
    "$scripts/gds.tcl" > gds.log 2>&1 || code=$?
printf 'Magic GDS exit=%s\n' "$code" >> ../codigos.txt
test "$code" -eq 0
test -s CONTADOR4.gds
sha256sum CONTADOR4.gds > SHA256_GDS.txt
