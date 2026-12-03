#!/usr/bin/env bash
set -eu
export PDK_ROOT=${PDK_ROOT:-/usr/local/share/pdk} PDK=sky130A
scripts=$(cd "$(dirname "$0")" && pwd)
cd "$1"
attempt=$2
app=${KLAYOUT_EXE:?Configura KLAYOUT_EXE para la GUI de Windows}
macro=$(wslpath -w "$scripts/inspeccionar_gds.py")
lyp=$(wslpath -w "$PDK_ROOT/$PDK/libs.tech/klayout/tech/sky130A.lyp")
status=0
for cell in PREDEC_AB DEC38; do
    gds=$(wslpath -w "$PWD/$cell.gds")
    base=${cell}_klayout_${attempt}
    report=$(wslpath -w "$PWD/$base.json")
    args=(-z -ne -nc -rx -r "$macro" -rd "gds_path=$gds" -rd "report_path=$report" -rd "layer_props=$lyp")
    test ! -e "$base.log"
    {
        printf 'Comando'; printf ' %q' "$app" "${args[@]}"; printf '\n'
        sha256sum "$cell.gds"
        if timeout 45s "$app" "${args[@]}"; then code=0; else code=$?; fi
        printf 'KLayout exit=%s\n' "$code"
    } > "$base.log" 2>&1
    cat "$base.log"
    if [[ $code != 0 || ! -s $base.json ]]; then status=1; fi
done
exit "$status"
