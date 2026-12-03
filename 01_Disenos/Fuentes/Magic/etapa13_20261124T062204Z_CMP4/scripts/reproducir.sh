#!/usr/bin/env bash
set -euo pipefail
export PDK_ROOT=/usr/local/share/pdk PDK=sky130A
scripts=$(cd "$(dirname "$0")" && pwd)
base=$(dirname "$scripts")
run=$base/$(date -u +%Y%m%dT%H%M%SZ)_${1:-reproduccion}
(cd "$base" && sha256sum --quiet --check SHA256_ENTRADAS.txt)
mkdir "$run"
printf '%s\n' "$run"
cd "$run"
exec > reproducir.log 2>&1
set -x
date -u +%FT%TZ
bash "$scripts/pre.sh" "$run"
python3 -B "$scripts/evaluar.py" pre > evaluar_pre.log 2>&1
bash "$scripts/post.sh" "$run"
python3 -B "$scripts/evaluar.py" post > evaluar_post.log 2>&1
bash "$scripts/cierre_fisico.sh" "$run"
python3 -B "$scripts/graficas.py" > graficas.log 2>&1
date -u +%FT%TZ
