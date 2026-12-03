#!/usr/bin/env bash
set -euo pipefail
export PDK_ROOT=/usr/local/share/pdk PDK=sky130A
base=$(cd "$(dirname "$0")/.." && pwd)
cd "$base"
label=${1:-reproduccion}
[[ "$label" == principal || "$label" == reproduccion ]]
run="$base/$(date -u +%Y%m%dT%H%M%SZ)_$label"
mkdir "$run"
cd "$run"
printf '%s\n' "$run"
{
    date -u
    printf 'CWD=%s\nPDK_ROOT=%s\nPDK=%s\n' "$PWD" "$PDK_ROOT" "$PDK"
    /usr/local/bin/xschem --version
    /usr/local/bin/ngspice --version
    python3 --version
} > entorno.log 2>&1

run_tool() {
    local logfile=$1 code=0
    shift
    printf 'CWD=%q ' "$PWD" >> "$run/comandos.log"
    printf '%q ' "$@" >> "$run/comandos.log"
    printf '\n' >> "$run/comandos.log"
    "$@" > "$logfile" 2>&1 || code=$?
    printf '%s/%s exit=%s\n' "$PWD" "$logfile" "$code" >> "$run/comandos.log"
    return "$code"
}

run_tool entradas.log bash -c 'cd "$1" && sha256sum -c SHA256_ENTRADAS.txt && sha256sum -c referencias/SHA256_MODELOS_TT.txt' _ "$base"
for cell in inver TB_INV_AMP; do
    subckt=1
    if [[ "$cell" == TB_INV_AMP ]]; then subckt=0; fi
    run_tool "${cell}_xschem.log" env -u DISPLAY /usr/local/bin/xschem -x -n -s -q \
        --rcfile "$base/diseno/xschemrc" --tcl "set top_is_subckt $subckt" -o "$PWD" "$base/diseno/$cell.sch"
    test -s "$cell.spice"
done
python3 -B "$base/scripts/caracterizar.py" pre

mkdir -p fisico/gds_reimportado
# Magic trabaja sobre una copia aislada de la celda con geometría idéntica.
cp "$base/referencias/INV.mag" fisico/
ln -s "$(realpath "$base/referencias/INV.gds")" fisico/INV.gds
rcfile="$PDK_ROOT/$PDK/libs.tech/magic/sky130A.magicrc"
setup="$PDK_ROOT/$PDK/libs.tech/netgen/sky130A_setup.tcl"
cd fisico
run_tool magic.log /usr/local/bin/magic -dnull -noconsole -rcfile "$rcfile" "$base/scripts/fisico.tcl"
grep -Fx 'DRC_COUNT INV 0' magic.log
cd "$run"
python3 -B "$base/scripts/verificar_rc.py"
python3 -B "$base/scripts/caracterizar.py" post
run_tool fisico/netgen.log /usr/local/bin/netgen -batch lvs 'fisico/INV_lvs.spice INV' 'inver.spice inver' "$setup" fisico/INV_lvs.out
grep -Fx 'Final result: Circuits match uniquely.' fisico/INV_lvs.out
grep -Fx 'Cell pin lists are equivalent.' fisico/INV_lvs.out
cd fisico/gds_reimportado
ln -s ../INV.gds
run_tool magic.log /usr/local/bin/magic -dnull -noconsole -rcfile "$rcfile" "$base/scripts/reimportar.tcl"
grep -Fx 'DRC_COUNT GDS_INV 0' magic.log
run_tool netgen.log /usr/local/bin/netgen -batch lvs 'INV_gds_lvs.spice INV' '../../inver.spice inver' "$setup" INV_gds_lvs.out
grep -Fx 'Final result: Circuits match uniquely.' INV_gds_lvs.out
grep -Fx 'Cell pin lists are equivalent.' INV_gds_lvs.out
cd "$run"
python3 -B "$base/scripts/comparar.py"
