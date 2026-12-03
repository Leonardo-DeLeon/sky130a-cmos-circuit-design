#!/usr/bin/env bash
set -eu
export PDK_ROOT=/usr/local/share/pdk PDK=sky130A
scripts=$(cd "$(dirname "$0")" && pwd)
project=$(dirname "$scripts")
run=$project/$(date -u +%Y%m%dT%H%M%SZ)_reproduccion
mkdir "$run"
printf '%s\n' "$run"
cd "$run"
exec > traza.log 2>&1
set -x
date -u +%FT%TZ
magicrc=$PDK_ROOT/$PDK/libs.tech/magic/sky130A.magicrc
netgen_setup=$PDK_ROOT/$PDK/libs.tech/netgen/sky130A_setup.tcl
env -u DISPLAY /usr/local/bin/xschem -x -v
/usr/local/bin/ngspice -v
for cell in MUX2 MUX4; do
    env -u DISPLAY /usr/local/bin/xschem -x -q -n -s --rcfile "$project/diseno/xschemrc" \
        --tcl 'set top_is_subckt 1' -o "$run" "$project/diseno/$cell.sch" > "${cell}_xschem.log" 2>&1
    test -s "$cell.spice"
done
bash "$scripts/electrica.sh" "$run" pre
python3 -B "$scripts/evaluar.py" > pre_verificacion.log
mkdir fisico
cd fisico
python3 -B "$scripts/fisico.py"
magic_run() {
    local log=$1 script=$2 code
    if /usr/local/bin/magic -dnull -noconsole -rcfile "$magicrc" "$script" > "$log" 2>&1; then code=0; else code=$?; fi
    printf '%s exit=%s\n' "$log" "$code"
    return "$code"
}
magic_run generar.log generar.tcl
magic_run drc.log "$scripts/drc.tcl"
for cell in INV NAND2 MUX2 MUX4; do
    grep -Fx "DRC_COUNT $cell 0" drc.log
done
for cell in MUX2 MUX4; do
    export MUX_CELL=$cell
    magic_run "${cell}_lvs_ext.log" "$scripts/extraer_lvs.tcl"
    mkdir "${cell}_rc"
    cp -- *.mag "${cell}_rc/"
    (
        cd "${cell}_rc"
        magic_run extraer.log "$scripts/extraer_rc.tcl"
        cp "${cell}_RC.spice" "$run/${cell}_parasitos.spice"
    )
done
cd "$run"
bash "$scripts/electrica.sh" "$run" post
python3 -B "$scripts/evaluar.py" --post > post_verificacion.log
for cell in MUX2 MUX4; do
    /usr/local/bin/netgen -batch lvs "fisico/${cell}_lvs.spice $cell" "$cell.spice $cell" \
        "$netgen_setup" "${cell}_lvs.out" > "${cell}_netgen.log" 2>&1
    grep -Fx 'Final result: Circuits match uniquely.' "${cell}_lvs.out"
done
cd fisico
magic_run gds.log "$scripts/gds.tcl"
sha256sum MUX2.gds MUX4.gds
date -u +%FT%TZ
