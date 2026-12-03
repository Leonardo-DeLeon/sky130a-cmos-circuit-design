#!/usr/bin/env bash
set -euo pipefail
export PDK_ROOT=/usr/local/share/pdk PDK=sky130A
scripts=$(cd "$(dirname "$0")" && pwd)
cd "$scripts/.."
run=$(date -u +%Y%m%dT%H%M%SZ)_${1:-reproduccion}
mkdir "$run"
printf '%s/%s\n' "$PWD" "$run"
(
    set -x
    date -u +%FT%TZ
    for script in pre fisico post cierre_fisico; do
        "$scripts/$script.sh" "$run"
    done
    date -u +%FT%TZ
) > "$run/reproducir.log" 2>&1
