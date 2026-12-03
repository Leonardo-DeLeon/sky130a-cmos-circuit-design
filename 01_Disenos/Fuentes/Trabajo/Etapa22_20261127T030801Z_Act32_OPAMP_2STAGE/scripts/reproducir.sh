#!/usr/bin/env bash
set -euo pipefail
export PDK_ROOT=/usr/local/share/pdk PDK=sky130A OP_TOP=OPAMP_2STAGE
base=$(cd "$(dirname "$0")/.." && pwd)
label=${1:-reproduccion}
[[ "$label" == principal || "$label" == reproduccion ]]
run="$base/$(date -u +%Y%m%dT%H%M%S%NZ)_$label"
mkdir "$run"
printf '%s\n' "$run"
cd "$base"
sha256sum -c SHA256_ENTRADAS.txt > "$run/entradas.log"
sha256sum -c referencias/SHA256_MODELOS_PDK.txt >> "$run/entradas.log"
tech="$PDK_ROOT/$PDK/libs.tech"
mrc="$tech/magic/sky130A.magicrc"
setup="$tech/netgen/sky130A_setup.tcl"
history="$run/comandos.log"
top=$OP_TOP
cd "$run"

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
    rg -Fx 'Final result: Circuits match uniquely.' "$1"
    rg -Fx 'Cell pin lists are equivalent.' "$1"
    ! rg -in 'Property errors were found|property mismatch|do not match' "$1"
}

{
    date -u
    env -u DISPLAY /usr/local/bin/xschem --version
    /usr/local/bin/ngspice --version
    /usr/local/bin/magic --version
    python3 --version
    printf 'PDK_ROOT=%s\nPDK=%s\n' "$PDK_ROOT" "$PDK"
} > entorno.log 2>&1

for sch in "$base"/diseno/*.sch; do
    cell=${sch##*/}
    cell=${cell%.sch}
    flag=0
    [[ "$cell" != "$top" && "$cell" != OPAMP_ETAPA1 ]] || flag=1
    logged "${cell}_xschem.log" env -u DISPLAY /usr/local/bin/xschem -x -n -s -q \
        --rcfile "$base/diseno/xschemrc" --tcl "set top_is_subckt $flag" -o "$PWD" "$sch"
    test -s "$cell.spice"
    logged "${cell}_svg.log" env -u DISPLAY /usr/local/bin/xschem -x --rcfile "$base/diseno/xschemrc" \
        --command "xschem zoom_full; xschem print svg {$PWD/$cell.svg}; exit" "$sch"
    test -s "$cell.svg"
done

mkdir directo
cd directo
for step in DC AC ESTABILIDAD TRAN RECHAZO; do
    logged "${step}.log" /usr/local/bin/ngspice -n -b "../${top}_${step}.spice"
    test -s "${step,,}.raw"
    ! rg -in '^Error|aborted|no such vector' "${step}.log"
done
cd "$run"

analysis_py=${SKY130_MPL_PYTHON:-python3}
if ! "$analysis_py" -B -c 'import numpy, matplotlib' 2>/dev/null; then
    analysis_py=/ruta/historica/dependencia-externa-omitida
fi
case_args=()
[[ "$label" == principal ]] || case_args=(--nominal)
logged pre.log env MPLCONFIGDIR="$run/.mplcache" "$analysis_py" -B "$base/scripts/caracterizar.py" pre "${case_args[@]}"
mkdir fisico
cd fisico
logged generar.log /usr/local/bin/magic -dnull -noconsole -rcfile "$mrc" "$base/scripts/layout.tcl"
test -s "$top.mag"
logged magic.log /usr/local/bin/magic -dnull -noconsole -rcfile "$mrc" "$base/scripts/fisico.tcl"
rg -Fx "DRC_COUNT $top 0" magic.log
cd "$run"
logged verificar_rc.log python3 -B "$base/scripts/verificar_rc.py"
logged post.log env MPLCONFIGDIR="$run/.mplcache" "$analysis_py" -B "$base/scripts/caracterizar.py" post "${case_args[@]}"

cd fisico
logged netgen.log /usr/local/bin/netgen -batch lvs "${top}_lvs.spice $top" "../$top.spice $top" "$setup" "${top}_lvs.out"
check_lvs "${top}_lvs.out"
logged gds.log /usr/local/bin/magic -dnull -noconsole -rcfile "$mrc" "$base/scripts/gds.tcl"
test -s "$top.gds"
sha256sum "$top.gds" > sha256_gds.txt
mkdir reimportado
cd reimportado
ln -s "../$top.gds"
logged magic.log /usr/local/bin/magic -dnull -noconsole -rcfile "$mrc" "$base/scripts/reimportar.tcl"
rg -Fx "DRC_COUNT GDS_$top 0" magic.log
logged netgen.log /usr/local/bin/netgen -batch lvs "${top}_gds_lvs.spice $top" "../../$top.spice $top" "$setup" "${top}_gds_lvs.out"
check_lvs "${top}_gds_lvs.out"
cd ..

klayout_py=${SKY130_KLAYOUT_PYTHON:-python3}
if ! "$klayout_py" -B -c 'import klayout.db, klayout.lay' 2>/dev/null; then
    klayout_py=@PERFIL_HISTORICO@/proyectos/proyecto externo omitido/.tools/klayout-0.30.14/venv/bin/python
fi
logged klayout.log "$klayout_py" -B "$base/scripts/inspeccionar_gds.py" "$top.gds"
rg -Fx "KLAYOUT_OK $top" klayout.log
cd "$run"
logged comparacion.log python3 -B "$base/scripts/comparar.py"
logged graficas.log env MPLCONFIGDIR="$run/.mplcache" "$analysis_py" -B "$base/scripts/graficar.py"
"$base/scripts/sellar.sh"
printf 'CORRIDA_VERIFICADA %s\n' "$run"
