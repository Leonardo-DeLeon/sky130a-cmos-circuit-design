#!/usr/bin/env bash
set -euo pipefail
export PDK_ROOT=/usr/local/share/pdk PDK=sky130A
scripts=$(cd "$(dirname "$0")" && pwd)
cd "$1"
test -s post/resultados.json
code=0
/usr/local/bin/netgen -batch lvs 'fisico/DFF_MS_lvs.spice DFF_MS' 'DFF_MS.spice DFF_MS' \
    "$PDK_ROOT/$PDK/libs.tech/netgen/sky130A_setup.tcl" DFF_MS_lvs.out > netgen.log 2>&1 || code=$?
printf 'Netgen LVS exit=%s\n' "$code" >> codigos.txt
test "$code" -eq 0
grep -F 'Circuits match uniquely.' DFF_MS_lvs.out
! grep -Ei 'do not match|property errors were found|failed|mismatch' DFF_MS_lvs.out
cd fisico
code=0
/usr/local/bin/magic -dnull -noconsole -rcfile "$PDK_ROOT/$PDK/libs.tech/magic/sky130A.magicrc" \
    "$scripts/gds.tcl" > gds.log 2>&1 || code=$?
printf 'Magic GDS exit=%s\n' "$code" >> ../codigos.txt
test "$code" -eq 0
test -s DFF_MS.gds
sha256sum DFF_MS.gds > SHA256_GDS.txt
