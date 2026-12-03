#!/usr/bin/env bash
set -euo pipefail
export PDK_ROOT=/usr/local/share/pdk PDK=sky130A
project=$(cd "$(dirname "$0")/.." && pwd)
cd "$1/fisico"
app="${KLAYOUT_EXE:-klayout}"
args=(-z -ne -nc -rx -r "$(wslpath -w "$project/scripts/inspect_gds.py")"
      -rd "gds_path=$(wslpath -w "$PWD/CONTADOR4.gds")"
      -rd "report_path=$(wslpath -w "$PWD/CONTADOR4_klayout.json")"
      -rd "jk_path=$(wslpath -w "$project/referencias/JK_FF_verificado.gds")"
      -rd "layer_props=$(wslpath -w "$PDK_ROOT/$PDK/libs.tech/klayout/tech/sky130A.lyp")")
log=${2:-klayout.log}
test ! -e "$log"
code=0
{
    printf '%q ' "$app" "${args[@]}"
    printf '\n'
    sha256sum CONTADOR4.gds
    timeout 50s "$app" "${args[@]}" || code=$?
    printf 'KLayout exit=%s\n' "$code"
} > "$log" 2>&1
printf 'KLayout %s exit=%s\n' "$log" "$code" >> ../codigos.txt
cat "$log"
test "$code" -eq 0
test -s CONTADOR4_klayout.json
test -s CONTADOR4_klayout.png
