#!/usr/bin/env bash
set -eu
export PDK_ROOT=/usr/local/share/pdk PDK=sky130A
scripts=$(cd "$(dirname "$0")" && pwd)
cd "$1"
tag=$2
app="${KLAYOUT_EXE:-klayout}"
macro=$(wslpath -w "$scripts/inspeccionar_gds.py")
lyp=$(wslpath -w "$PDK_ROOT/$PDK/libs.tech/klayout/tech/sky130A.lyp")
gds=$(wslpath -w "$PWD/FULL_ADDER.gds")
base=FULL_ADDER_klayout_$tag
report=$(wslpath -w "$PWD/$base.json")
args=(-z -ne -nc -rx -r "$macro" -rd "gds_path=$gds" -rd "report_path=$report" -rd "layer_props=$lyp")
test ! -e "$base.log"
{
    printf 'Comando'; printf ' %q' "$app" "${args[@]}"; printf '\n'
    sha256sum FULL_ADDER.gds
    if timeout 45s "$app" "${args[@]}"; then code=0; else code=$?; fi
    printf 'KLayout exit=%s\n' "$code"
} > "$base.log" 2>&1
cat "$base.log"
test "$code" -eq 0
test -s "$base.json"
