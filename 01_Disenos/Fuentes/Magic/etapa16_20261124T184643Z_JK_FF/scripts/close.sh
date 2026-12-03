#!/usr/bin/env bash
set -euo pipefail
export PDK_ROOT=/usr/local/share/pdk PDK=sky130A
scripts=$(cd "$(dirname "$0")" && pwd)
cd "$1"
test -s post/resultados_functional.json || test -s post/resultados.json
code=0
/usr/local/bin/netgen -batch lvs 'fisico/JK_FF_lvs.spice JK_FF' 'JK_FF.spice JK_FF' \
    "$PDK_ROOT/$PDK/libs.tech/netgen/sky130A_setup.tcl" JK_FF_lvs.out > netgen.log 2>&1 || code=$?
printf 'Netgen LVS exit=%s\n' "$code" >> codigos.txt
test "$code" -eq 0
grep -F 'Circuits match uniquely.' JK_FF_lvs.out
! grep -Ei 'do not match|property errors were found|failed|mismatch' JK_FF_lvs.out
cd fisico
code=0
/usr/local/bin/magic -dnull -noconsole -rcfile "$PDK_ROOT/$PDK/libs.tech/magic/sky130A.magicrc" \
    "$scripts/gds.tcl" > gds.log 2>&1 || code=$?
printf 'Magic GDS exit=%s\n' "$code" >> ../codigos.txt
test "$code" -eq 0
test -s JK_FF.gds
sha256sum JK_FF.gds > SHA256_GDS.txt
