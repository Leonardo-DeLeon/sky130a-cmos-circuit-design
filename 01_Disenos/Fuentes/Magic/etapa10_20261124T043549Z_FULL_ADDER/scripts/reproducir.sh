#!/usr/bin/env bash
set -euo pipefail
export PDK_ROOT=/usr/local/share/pdk PDK=sky130A TOP_CELL=FULL_ADDER
scripts=$(cd "$(dirname "$0")" && pwd)
base=$(dirname "$scripts")
run=$base/$(date -u +%Y%m%dT%H%M%SZ)_reproduccion
mkdir "$run"
printf '%s\n' "$run"
cd "$run"
exec > traza.log 2>&1
set -x
date -u +%FT%TZ
env -u DISPLAY /usr/local/bin/xschem -x -v
/usr/local/bin/ngspice -v
bash "$scripts/netlists.sh" "$run"
bash "$scripts/electrica.sh" "$run" pre
/usr/local/bin/ngspice -n -b TB_FULL_ADDER.spice > TB_FULL_ADDER_ngspice.log 2>&1
test -s TB_FULL_ADDER_tran.tsv
python3 -B "$scripts/evaluar.py" > verificacion_pre.log 2>&1
mkdir fisico
cd fisico
rc=$PDK_ROOT/$PDK/libs.tech/magic/sky130A.magicrc
magic_batch() {
    local label=$1 script=$2 code
    if /usr/local/bin/magic -dnull -noconsole -rcfile "$rc" "$script" > "$label.log" 2>&1; then code=0; else code=$?; fi
    printf 'Magic %s exit=%s\n' "$label" "$code" | tee -a "$run/codigos.txt"
    return "$code"
}
python3 -B "$scripts/fisico.py"
magic_batch generar generar.tcl
magic_batch drc "$scripts/drc.tcl"
for cell in AND2_COMPACT XOR2_CMOS HALF_ADDER OR2 FULL_ADDER; do
    grep -Fx "DRC_COUNT $cell 0" drc.log
done
magic_batch extraer_lvs "$scripts/extraer_lvs.tcl"
mkdir rc
cp -- *.mag rc/
cd rc
magic_batch extraer_rc "$scripts/extraer_rc.tcl"
cp FULL_ADDER_RC.spice "$run/FULL_ADDER_parasitos.spice"
cd "$run"
bash "$scripts/electrica.sh" "$run" post
python3 -B "$scripts/evaluar.py" --post > verificacion_post.log 2>&1
python3 -B "$scripts/analizar_acarreo.py" > analisis_acarreo_interno.json
bash "$scripts/lvs_gds.sh" "$run" fisico
date -u +%FT%TZ
