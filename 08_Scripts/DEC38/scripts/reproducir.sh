#!/usr/bin/env bash
set -euo pipefail
export PDK_ROOT=${PDK_ROOT:-/usr/local/share/pdk} PDK=${PDK:-sky130A}
scripts=$(cd "$(dirname "$0")" && pwd)
project=$(dirname "$scripts")
runs=${SKY130_RUNS:-"$project/../../02_Simulaciones/Corridas"}
mkdir -p "$runs"
run=$(mktemp -d "$runs/$(date -u +%Y%m%dT%H%M%SZ)_DEC38_XXXXXX")
printf '%s\n' "$run"
cd "$run"
exec > traza.log 2>&1
set -x
date -u +%FT%TZ
env -u DISPLAY "${SKY130_XSCHEM:-xschem}" -x -v
"${SKY130_NGSPICE:-ngspice}" -v
for cell in PREDEC_AB DEC38; do
    env -u DISPLAY "${SKY130_XSCHEM:-xschem}" -x -q -n -s --rcfile "$project/diseno/xschemrc" \
        --tcl 'set top_is_subckt 1' -o "$run" "$project/diseno/$cell.sch" > "${cell}_xschem.log" 2>&1
    test -s "$cell.spice"
done
bash "$scripts/electrica.sh" "$run" pre
"${SKY130_PYTHON:-python3}" -B "$scripts/evaluar.py" > verificacion_pre.log 2>&1
mkdir fisico
cd fisico
magicrc=$PDK_ROOT/$PDK/libs.tech/magic/sky130A.magicrc
run_magic() {
    local log=$1 script=$2 code
    if "${SKY130_MAGIC:-magic}" -dnull -noconsole -rcfile "$magicrc" "$script" > "$log" 2>&1; then code=0; else code=$?; fi
    printf 'Magic %s exit=%s\n' "$log" "$code" | tee -a "$run/codigos.txt"
    return "$code"
}
"${SKY130_PYTHON:-python3}" -B "$scripts/fisico.py"
run_magic generar.log generar.tcl
run_magic drc.log "$scripts/drc.tcl"
for cell in INV AND2_COMPACT PREDEC_AB DEC38; do
    grep -Fx "DRC_COUNT $cell 0" drc.log
done
for cell in PREDEC_AB DEC38; do
    export TOP_CELL=$cell
    run_magic "${cell}_extract_lvs.log" "$scripts/extraer_lvs.tcl"
    test -s "${cell}_lvs.spice"
done
mkdir rc
cp -- *.mag rc/
cd rc
run_magic extraer_rc.log "$scripts/extraer_rc.tcl"
cp DEC38_RC.spice "$run/DEC38_parasitos.spice"
cd "$run"
bash "$scripts/electrica.sh" "$run" post
"${SKY130_PYTHON:-python3}" -B "$scripts/evaluar.py" --post > verificacion_post.log 2>&1
bash "$scripts/lvs_gds.sh" "$run" fisico
if [[ -n ${SKY130_KLAYOUT_PYTHON:-} ]]; then
    for cell in PREDEC_AB DEC38; do
        "$SKY130_KLAYOUT_PYTHON" -I "$project/../inspeccionar_gds.py"             "$run/fisico/$cell.gds" "$run/fisico/$cell.klayout.json" > "$run/fisico/${cell}_klayout_api.log" 2>&1
    done
else
    printf 'KLayout API pendiente. Configure el entorno para inspeccionar GDSII.\n'
fi
date -u +%FT%TZ
