#!/usr/bin/env bash
set -euo pipefail
export PDK_ROOT=/usr/local/share/pdk PDK=sky130A
scripts=$(cd "$(dirname "$0")" && pwd)
cd "$1"
exec > cierre_fisico.log 2>&1
set -x
date -u +%FT%TZ
setup=$PDK_ROOT/$PDK/libs.tech/netgen/sky130A_setup.tcl
code=0
/usr/local/bin/netgen -batch lvs 'fisico/RCA4_lvs.spice RCA4' 'RCA4.spice RCA4' \
    "$setup" RCA4_lvs.out > RCA4_netgen.log 2>&1 || code=$?
printf 'Netgen LVS exit=%s\n' "$code" >> codigos.txt
test "$code" -eq 0
grep -Fx 'Final result: Circuits match uniquely.' RCA4_lvs.out
python3 -B "$scripts/verificar_fisico.py" > control_fisico.log 2>&1
cd fisico
rcfile=$PDK_ROOT/$PDK/libs.tech/magic/sky130A.magicrc
code=0
/usr/local/bin/magic -dnull -noconsole -rcfile "$rcfile" "$scripts/gds.tcl" > gds.log 2>&1 || code=$?
printf 'Magic GDS exit=%s\n' "$code" >> ../codigos.txt
test "$code" -eq 0
test -s RCA4.gds
sha256sum RCA4.gds > SHA256_GDS.txt
date -u +%FT%TZ
