#!/usr/bin/env bash
set -euo pipefail
export PDK_ROOT=/usr/local/share/pdk PDK=sky130A
base=$(cd "$(dirname "$0")/.." && pwd)
run=$(realpath "$1")
app="${KLAYOUT_EXE:-klayout}"
for top in CS_AMP CS_TRIODE_LOAD; do
    cd "$run/$top/fisico"
    test ! -e klayout.log
    args=(-z -ne -nc -rx -r "$(wslpath -w "$base/scripts/inspeccionar_gds.rb")"
          -rd "top=$top" -rd "gds=$(wslpath -w "$PWD/$top.gds")"
          -rd "lyp=$(wslpath -w "$PDK_ROOT/$PDK/libs.tech/klayout/tech/sky130A.lyp")"
          -rd "png=$(wslpath -w "$PWD/${top}_klayout.png")")
    {
        printf 'CWD=%q ' "$PWD"
        printf '%q ' "$app" "${args[@]}"
        printf '\n'
        sha256sum "$top.gds"
        code=0
        timeout 45s "$app" "${args[@]}" || code=$?
        printf 'KLayout exit=%s\n' "$code"
        test "$code" -eq 0
    } > klayout.log 2>&1
    test -s "${top}_klayout.png"
    grep -Fx "KLAYOUT_OK $top" <(tr -d '\r' < klayout.log)
done
