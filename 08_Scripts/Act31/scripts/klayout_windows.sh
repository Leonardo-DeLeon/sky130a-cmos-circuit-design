#!/usr/bin/env bash
set -euo pipefail
export PDK_ROOT=${PDK_ROOT:-/usr/local/share/pdk} PDK=sky130A
scripts=$(cd "$(dirname "$0")" && pwd)
app=${KLAYOUT_EXE:?Configura KLAYOUT_EXE para la inspección Windows}
gds=$(realpath "$1")
lyp="$PDK_ROOT/$PDK/libs.tech/klayout/tech/sky130A.lyp"
args=(-z -ne -nc -rx -r "$(wslpath -w "$scripts/inspeccionar.rb")"
      -rd "gds=$(wslpath -w "$gds")" -rd "lyp=$(wslpath -w "$lyp")"
      -rd "png=$(wslpath -w "$PWD/CURRENT_SOURCE_windows.png")")
code=0
printf 'CWD=%q timeout 35s %q ' "$PWD" "$app"
printf '%q ' "${args[@]}"
printf '\n'
sha256sum "$gds"
timeout 35s "$app" "${args[@]}" || code=$?
printf 'exit=%s\n' "$code"
test "$code" = 0
test -s CURRENT_SOURCE_windows.png
