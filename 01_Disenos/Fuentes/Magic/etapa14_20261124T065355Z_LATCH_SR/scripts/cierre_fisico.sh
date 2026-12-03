#!/usr/bin/env bash
set -euo pipefail
export PDK_ROOT=/usr/local/share/pdk PDK=sky130A
project=$(cd "$(dirname "$0")/.." && pwd)
cd "$1"
exec > cierre_fisico.log 2>&1
set -x
date -u +%FT%TZ
setup=$PDK_ROOT/$PDK/libs.tech/netgen/sky130A_setup.tcl
code=0
/usr/local/bin/netgen -batch lvs 'fisico/LATCH_SR_lvs.spice LATCH_SR' 'LATCH_SR.spice LATCH_SR' \
  "$setup" LATCH_SR_lvs.out > netgen.log 2>&1 || code=$?
printf 'Netgen LVS exit=%s\n' "$code" >> codigos.txt
test "$code" -eq 0
grep -Fx 'Final result: Circuits match uniquely.' LATCH_SR_lvs.out
! grep -qiE 'property errors|pin mismatch|do not match' LATCH_SR_lvs.out
python3 -B "$project/scripts/cotejar_conectividad.py" > conectividad.json
cd fisico
code=0
/usr/local/bin/magic -dnull -noconsole -rcfile "$PDK_ROOT/$PDK/libs.tech/magic/sky130A.magicrc" \
  "$project/scripts/gds.tcl" > gds.log 2>&1 || code=$?
printf 'Magic GDS exit=%s\n' "$code" >> ../codigos.txt
test "$code" -eq 0
test -s LATCH_SR.gds
sha256sum LATCH_SR.gds > SHA256_GDS.txt
