#!/usr/bin/env bash
set -euo pipefail
export PDK_ROOT=/usr/local/share/pdk PDK=sky130A
project=$(cd "$(dirname "$0")/.." && pwd)
cd "$1/fisico"
tag=${2:-inspeccion}
out=DFF_MS_klayout_$tag
test ! -e "$out.log"
app="${KLAYOUT_EXE:-klayout}"
args=(-z -ne -nc -rx -r "$(wslpath -w "$project/scripts/inspect_gds.py")"
      -rd "gds_path=$(wslpath -w "$PWD/DFF_MS.gds")"
      -rd "report_path=$(wslpath -w "$PWD/$out.json")"
      -rd "sr_path=$(wslpath -w "$project/referencias/LATCH_SR_etapa14.gds")"
      -rd "inv_path=$(wslpath -w "$project/referencias/INV_verificado.gds")"
      -rd "and_path=$(wslpath -w "$project/referencias/AND2_verificado.gds")"
      -rd "layer_props=$(wslpath -w "$PDK_ROOT/$PDK/libs.tech/klayout/tech/sky130A.lyp")")
code=0
{
    printf 'Comando'
    printf ' %q' "$app" "${args[@]}"
    printf '\n'
    sha256sum DFF_MS.gds
    timeout 50s "$app" "${args[@]}" || code=$?
    printf 'KLayout exit=%s\n' "$code"
} > "$out.log" 2>&1
printf 'KLayout %s exit=%s\n' "$tag" "$code" >> ../codigos.txt
cat "$out.log"
test "$code" -eq 0
test -s "$out.json"
test -s "$out.png"
