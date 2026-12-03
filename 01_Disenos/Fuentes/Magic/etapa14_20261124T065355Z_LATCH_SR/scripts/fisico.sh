#!/usr/bin/env bash
set -euo pipefail
export PDK_ROOT=/usr/local/share/pdk PDK=sky130A TOP_CELL=LATCH_SR
project=$(cd "$(dirname "$0")/.." && pwd)
source_nor=../NOR2_COMPACT/etapa1_20261123T221824Z/historico_work/NOR2_COMPACT.mag
cd "$project"
source_nor="$PWD/$source_nor"
cd "$1"
run_path=$PWD
exec > fisico_flujo.log 2>&1
set -x
date -u +%FT%TZ
mkdir fisico
cd fisico
cp "$source_nor" NOR2_COMPACT.mag
python3 -B "$project/scripts/layout.py"
rcfile=$PDK_ROOT/$PDK/libs.tech/magic/sky130A.magicrc
magic_run() {
    local stage=$1 code=0
    /usr/local/bin/magic -dnull -noconsole -rcfile "$rcfile" "$project/scripts/$stage.tcl" > "$stage.log" 2>&1 || code=$?
    printf 'Magic %s exit=%s\n' "$stage" "$code" >> "$run_path/codigos.txt"
    return "$code"
}
magic_run drc
grep -Fx 'DRC_COUNT NOR2_COMPACT 0' drc.log
grep -Fx 'DRC_COUNT LATCH_SR 0' drc.log
magic_run extraer_lvs
test -s LATCH_SR_lvs.spice
mkdir rc
cp NOR2_COMPACT.mag LATCH_SR.mag rc/
cd rc
magic_run extraer_rc
test -s LATCH_SR_RC.spice
cp LATCH_SR_RC.spice ..
