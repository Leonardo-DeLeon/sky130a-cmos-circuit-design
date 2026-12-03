#!/usr/bin/env bash
set -euo pipefail
export PDK_ROOT=/usr/local/share/pdk PDK=sky130A
base=$(cd "$(dirname "$0")/.." && pwd)
cd "$1/fisico"
app="${KLAYOUT_EXE:-klayout}"
test ! -e klayout.log
args=(-z -ne -nc -rx -r "$(wslpath -w "$base/scripts/inspeccionar_gds.rb")"
      -rd "gds=$(wslpath -w "$(realpath INV.gds)")"
      -rd "lyp=$(wslpath -w "$PDK_ROOT/$PDK/libs.tech/klayout/tech/sky130A.lyp")"
      -rd "png=$(wslpath -w "$PWD/INV_klayout.png")")
{
    printf 'CWD=%q ' "$PWD"
    printf '%q ' "$app" "${args[@]}"
    printf '\n'
    sha256sum INV.gds
    code=0
    timeout 45s "$app" "${args[@]}" || code=$?
    printf 'KLayout exit=%s\n' "$code"
    test "$code" -eq 0
} > klayout.log 2>&1
test -s INV_klayout.png
grep -Fx KLAYOUT_INV_OK <(tr -d '\r' < klayout.log)
