#!/usr/bin/env bash
set -euo pipefail
export PDK_ROOT=/usr/local/share/pdk PDK=sky130A
export OMP_THREAD_LIMIT=1 OMP_WAIT_POLICY=PASSIVE
unit=$(cd "$(dirname "$0")/.." && pwd)
mode=${1:-reproduccion}
[[ "$mode" == reproduccion || "$mode" == principal ]]
run="$unit/$(date -u +%Y%m%dT%H%M%S%NZ)_$mode"
mkdir "$run"
printf 'CORRIDA %s\n' "$run"
cd "$unit"
sha256sum -c SHA256_ENTRADAS.txt > "$run/entradas.log"
sha256sum -c referencias/SHA256_ORIGINALES.txt >> "$run/entradas.log"
sha256sum -c referencias/SHA256_MODELOS_PDK.txt >> "$run/entradas.log"

tech="$PDK_ROOT/$PDK/libs.tech"
mrc="$tech/magic/sky130A.magicrc"
setup="$tech/netgen/sky130A_setup.tcl"
py=${SKY130_MPL_PYTHON:-python3}
if ! MPLCONFIGDIR="$run/.mplcache" "$py" -B -c 'import numpy, matplotlib' >/dev/null 2>&1; then
    py=/ruta/historica/dependencia-externa-omitida
fi
kpy=${SKY130_KLAYOUT_PYTHON:-python3}
if ! "$kpy" -B -c 'import klayout.db, klayout.lay' >/dev/null 2>&1; then
    kpy=@PERFIL_HISTORICO@/proyectos/proyecto externo omitido/.tools/klayout-0.30.14/venv/bin/python
fi
export MPLCONFIGDIR="$run/.mplcache"

logged() {
    local logfile=$1 code=0
    shift
    printf 'CWD=%q ' "$PWD" >> "$run/comandos.log"
    printf '%q ' "$@" >> "$run/comandos.log"
    printf '\n' >> "$run/comandos.log"
    "$@" > "$logfile" 2>&1 || code=$?
    printf '%s/%s exit=%s\n' "$PWD" "$logfile" "$code" >> "$run/comandos.log"
    return "$code"
}

lvs() {
    local stem=$1 schema=$2
    logged "$stem.netgen.log" /usr/local/bin/netgen -batch lvs         "$stem.spice RING5_FLAT" "$schema RING5" "$setup" "$stem.out"
    rg -Fx 'Final result: Circuits match uniquely.' "$stem.out"
    rg -Fx 'Cell pin lists are equivalent.' "$stem.out"
    ! rg -in 'Property errors were found|property mismatch|do not match' "$stem.out"
}

cd "$run"
{
    date -u
    printf 'PDK_ROOT=%s\nPDK=%s\nOMP_THREAD_LIMIT=%s\nOMP_WAIT_POLICY=%s\n' "$PDK_ROOT" "$PDK" "$OMP_THREAD_LIMIT" "$OMP_WAIT_POLICY"
    env -u DISPLAY /usr/local/bin/xschem --version
    /usr/local/bin/ngspice --version
    /usr/local/bin/magic --version
    "$py" -B -c 'import sys, numpy, matplotlib; print(sys.version, numpy.__version__, matplotlib.__version__)'
    "$kpy" -B -c 'import klayout.db; print(klayout.db.__version__)'
    cat "$PDK_ROOT/$PDK/.config/nodeinfo.json"
} > entorno.log 2>&1
mkdir xschem
cd xschem
for schematic in "$unit"/diseno/*.sch; do
    name=$(basename "$schematic" .sch)
    flag=0
    case "$name" in RING5|inver) flag=1;; esac
    logged "$name.xschem.log" env -u DISPLAY /usr/local/bin/xschem -x -n -s -q         --rcfile "$unit/diseno/xschemrc" --tcl "set top_is_subckt $flag" -o "$PWD" "$schematic"
    logged "$name.svg.log" env -u DISPLAY /usr/local/bin/xschem -x --rcfile "$unit/diseno/xschemrc"         --command "xschem zoom_full; xschem print svg {$PWD/$name.svg}; exit" "$schematic"
    test -s "$name.spice"
    test -s "$name.svg"
done
cd "$run"
logged pre.log "$py" -B "$unit/scripts/simular.py" pre "$mode"
mkdir fisico
cd fisico
cp "$unit/diseno/INV.mag" INV.mag
logged generar.log /usr/local/bin/magic -dnull -noconsole -rcfile "$mrc" "$unit/scripts/layout.tcl"
logged drc.log /usr/local/bin/magic -dnull -noconsole -rcfile "$mrc" "$unit/scripts/probar_drc.tcl"
rg -Fx 'DRC_COUNT RING5 0' drc.log
logged extraccion.log /usr/local/bin/magic -dnull -noconsole -rcfile "$mrc" "$unit/scripts/fisico.tcl"
rg -Fx 'DRC_COUNT RING5_FLAT 0' extraccion.log
cd "$run"
logged fisico/verificar_rc.log python3 -B "$unit/scripts/verificar_rc.py"
logged post.log "$py" -B "$unit/scripts/simular.py" post "$mode"
cd fisico
lvs RING5_lvs ../xschem/RING5.spice
logged gds.log /usr/local/bin/magic -dnull -noconsole -rcfile "$mrc" "$unit/scripts/gds.tcl"
sha256sum RING5.gds > sha256_gds.txt
logged klayout.log "$kpy" -B "$unit/scripts/inspeccionar_gds.py" RING5.gds
rg -Fx 'KLAYOUT_OK RING5' klayout.log
mkdir reimportado
cp RING5.gds reimportado/
cd reimportado
logged magic.log /usr/local/bin/magic -dnull -noconsole -rcfile "$mrc" "$unit/scripts/reimportar.tcl"
rg -Fx 'DRC_COUNT GDS_RING5 0' magic.log
rg -Fx 'DRC_COUNT GDS_RING5_FLAT 0' magic.log
lvs RING5_gds_lvs ../../xschem/RING5.spice
cd "$run"
logged fisico/verificar_gds.log python3 -B "$unit/scripts/verificar_rc.py" --gds
logged comparacion.log python3 -B "$unit/scripts/comparar.py"
logged graficas.log "$py" -B "$unit/scripts/graficar.py"
if [[ "$mode" == reproduccion && -s "$unit/referencias/REVISION_PRINCIPAL.txt" ]]; then
    revision=$(<"$unit/referencias/REVISION_PRINCIPAL.txt")
    if [[ -s "$unit/$revision/SHA256SUMS.txt" ]]; then
        logged cotejo.log python3 -B "$unit/scripts/cotejar.py" "$unit/$revision" "$run" "$run/cotejo.json"
    fi
fi

find . -type f ! -path './.mplcache/*' ! -name SHA256SUMS.txt -print0 | sort -z | xargs -0 sha256sum > SHA256SUMS.txt
sha256sum --quiet -c SHA256SUMS.txt
printf 'CORRIDA_VERIFICADA %s\n' "$run"
