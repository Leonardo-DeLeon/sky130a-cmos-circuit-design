#!/usr/bin/env bash
set -eu
export PDK_ROOT=/usr/local/share/pdk PDK=sky130A
scripts=$(cd "$(dirname "$0")" && pwd)
cd "$1"
suffix=$2
viewer="${KLAYOUT_EXE:-klayout}"
macro=$(wslpath -w "$scripts/inspeccionar_gds.py")
layers=$(wslpath -w "$PDK_ROOT/$PDK/libs.tech/klayout/tech/sky130A.lyp")
status=0
for cell in MUX2 MUX4; do
    gds=$(wslpath -w "$PWD/$cell.gds")
    report=$(wslpath -w "$PWD/${cell}_klayout_${suffix}.json")
    log=${cell}_klayout_${suffix}.log
    if [[ -e $log ]]; then exit 2; fi
    args=(-z -ne -nc -rx -r "$macro" -rd "gds_path=$gds" -rd "report_path=$report" -rd "layer_props=$layers")
    {
        printf 'Comando'; printf ' %q' "$viewer" "${args[@]}"; printf '\n'
        sha256sum "$cell.gds"
        if timeout 45s "$viewer" "${args[@]}"; then code=0; else code=$?; fi
        printf 'KLayout exit=%s\n' "$code"
    } > "$log" 2>&1
    cat "$log"
    if [[ $code != 0 || ! -s ${cell}_klayout_${suffix}.json ]]; then status=1; fi
done
exit "$status"
