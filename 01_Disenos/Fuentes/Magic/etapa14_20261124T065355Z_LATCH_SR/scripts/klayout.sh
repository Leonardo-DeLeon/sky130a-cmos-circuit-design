#!/usr/bin/env bash
set -euo pipefail
export PDK_ROOT=/usr/local/share/pdk PDK=sky130A
scripts=$(cd "$(dirname "$0")" && pwd)
cd "$1/fisico"
tag=$2
app="${KLAYOUT_EXE:-klayout}"
base=LATCH_SR_klayout_$tag
test ! -e "$base.log"
code=0
{
    macro=$(wslpath -w "$scripts/inspeccionar_gds.py")
    lyp=$(wslpath -w "$PDK_ROOT/$PDK/libs.tech/klayout/tech/sky130A.lyp")
    gds=$(wslpath -w "$PWD/LATCH_SR.gds")
    reference=$(wslpath -w "$scripts/../referencias/NOR2_COMPACT.gds")
    report=$(wslpath -w "$PWD/$base.json")
    args=(-z -ne -nc -rx -r "$macro" -rd "gds_path=$gds" -rd "report_path=$report"
          -rd "layer_props=$lyp" -rd "reference_path=$reference")
    printf 'Comando'; printf ' %q' "$app" "${args[@]}"; printf '\n'
    sha256sum LATCH_SR.gds
    timeout 45s "$app" "${args[@]}" || code=$?
    printf 'KLayout exit=%s\n' "$code"
} > "$base.log" 2>&1
printf 'KLayout %s exit=%s\n' "$tag" "$code" >> ../codigos.txt
cat "$base.log"
test "$code" -eq 0
test -s "$base.json"
