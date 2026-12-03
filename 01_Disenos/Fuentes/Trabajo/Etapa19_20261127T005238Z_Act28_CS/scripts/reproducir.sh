#!/usr/bin/env bash
set -euo pipefail
export PDK_ROOT=/usr/local/share/pdk PDK=sky130A
base=$(cd "$(dirname "$0")/.." && pwd)
label=${1:-reproduccion}
[[ "$label" == principal || "$label" == reproduccion ]]
run="$base/$(date -u +%Y%m%dT%H%M%SZ)_$label"
mkdir "$run"
printf '%s\n' "$run"
cd "$base"
sha256sum -c SHA256_ENTRADAS.txt > "$run/entradas.log"
sha256sum -c referencias/SHA256_MODELOS_TT.txt >> "$run/entradas.log"
{
    date -u
    env -u DISPLAY /usr/local/bin/xschem --version
    /usr/local/bin/ngspice --version
    python3 --version
    printf 'PDK_ROOT=%s\nPDK=%s\n' "$PDK_ROOT" "$PDK"
} > "$run/entorno.log" 2>&1
tech="$PDK_ROOT/$PDK/libs.tech"
mrc="$tech/magic/sky130A.magicrc"
setup="$tech/netgen/sky130A_setup.tcl"

logged() {
    local logfile=$1 code=0
    shift
    printf 'CWD=%q ' "$PWD" >> "$history"
    printf '%q ' "$@" >> "$history"
    printf '\n' >> "$history"
    "$@" > "$logfile" 2>&1 || code=$?
    printf '%s/%s exit=%s\n' "$PWD" "$logfile" "$code" >> "$history"
    return "$code"
}

check_lvs() {
    grep -Fx 'Final result: Circuits match uniquely.' "$1"
    grep -Fx 'Cell pin lists are equivalent.' "$1"
    if rg -in 'Property errors were found|property mismatch|do not match' "$1"; then
        return 1
    fi
}

characterize() (
    local top=$1 cell flag
    export CS_TOP="$top"
    mkdir "$run/$top"
    cd "$run/$top"
    history="$PWD/comandos.log"
    for cell in "$top" "${top}_TEST"; do
        flag=1
        if [[ "$cell" == *_TEST ]]; then flag=0; fi
        logged "${cell}_xschem.log" env -u DISPLAY /usr/local/bin/xschem -x -n -s -q \
            --rcfile "$base/diseno/xschemrc" --tcl "set top_is_subckt $flag" -o "$PWD" "$base/diseno/$cell.sch"
        test -s "$cell.spice"
    done
    logged pre_analizador.log python3 -B "$base/scripts/caracterizar.py" "$top" pre

    mkdir fisico
    cd fisico
    logged generar.log /usr/local/bin/magic -dnull -noconsole -rcfile "$mrc" "$base/scripts/layout.tcl"
    test -s "$top.mag"
    logged magic.log /usr/local/bin/magic -dnull -noconsole -rcfile "$mrc" "$base/scripts/fisico.tcl"
    grep -Fx "DRC_COUNT $top 0" magic.log
    cd ..
    logged verificar_rc.log python3 -B "$base/scripts/verificar_rc.py" "$top"
    logged post_analizador.log python3 -B "$base/scripts/caracterizar.py" "$top" post

    cd fisico
    logged netgen.log /usr/local/bin/netgen -batch lvs "${top}_lvs.spice $top" "../$top.spice $top" "$setup" "${top}_lvs.out"
    check_lvs "${top}_lvs.out"
    logged gds.log /usr/local/bin/magic -dnull -noconsole -rcfile "$mrc" "$base/scripts/gds.tcl"
    test -s "$top.gds"
    sha256sum "$top.gds" > "sha256_gds.txt"

    mkdir reimportado
    cd reimportado
    ln -s "../$top.gds"
    logged magic.log /usr/local/bin/magic -dnull -noconsole -rcfile "$mrc" "$base/scripts/reimportar.tcl"
    grep -Fx "DRC_COUNT GDS_$top 0" magic.log
    logged netgen.log /usr/local/bin/netgen -batch lvs "${top}_gds_lvs.spice $top" "../../$top.spice $top" "$setup" "${top}_gds_lvs.out"
    check_lvs "${top}_gds_lvs.out"

    cd ../..
    logged comparacion.log python3 -B "$base/scripts/comparar.py"
    if [[ "$label" == principal ]]; then
        mkdir vistas_xschem
        cd vistas_xschem
        for cell in "$top" "${top}_TEST"; do
            logged "${cell}.log" env -u DISPLAY /usr/local/bin/xschem -x --rcfile "$base/diseno/xschemrc" \
                --command "xschem zoom_full; xschem print svg {$PWD/$cell.svg}; exit" "$base/diseno/$cell.sch"
            test -s "$cell.svg"
        done
    fi
)

characterize CS_AMP &
amp=$!
characterize CS_TRIODE_LOAD &
triodo=$!
status=0
wait "$amp" || status=$?
wait "$triodo" || status=$?
exit "$status"
