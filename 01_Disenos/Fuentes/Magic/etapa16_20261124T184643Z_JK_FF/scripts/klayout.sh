#!/usr/bin/env bash
set -euo pipefail
export PDK_ROOT=/usr/local/share/pdk PDK=sky130A
project=$(cd "$(dirname "$0")/.." && pwd)
cd "$1/fisico"
tag=${2:-inspeccion}
out=JK_FF_klayout_$tag
test ! -e "$out.log"
app="${KLAYOUT_EXE:-klayout}"
args=(-z -ne -nc -rx -r "$(wslpath -w "$project/scripts/inspect_gds.py")"
      -rd "gds_path=$(wslpath -w "$PWD/JK_FF.gds")"
      -rd "report_path=$(wslpath -w "$PWD/$out.json")"
      -rd "dff_path=$(wslpath -w "$project/referencias/DFF_MS_verificado.gds")"
      -rd "or_path=$(wslpath -w "$project/referencias/OR2_verificado.gds")"
      -rd "layer_props=$(wslpath -w "$PDK_ROOT/$PDK/libs.tech/klayout/tech/sky130A.lyp")")
code=0
{
    printf 'Comando'
    printf ' %q' "$app" "${args[@]}"
    printf '\n'
    sha256sum JK_FF.gds
    timeout 50s "$app" "${args[@]}" || code=$?
    printf 'KLayout exit=%s\n' "$code"
} > "$out.log" 2>&1
printf 'KLayout %s exit=%s\n' "$tag" "$code" >> ../codigos.txt
cat "$out.log"
test "$code" -eq 0
test -s "$out.json"
test -s "$out.png"
