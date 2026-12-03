#!/usr/bin/env bash
set -euo pipefail
export PDK_ROOT=/usr/local/share/pdk PDK=sky130A
project=$(cd "$(dirname "$0")/.." && pwd)
cd "$1"
{
    date -u --iso-8601=seconds
    printf 'PWD=%s\nPDK_ROOT=%s\nPDK=%s\n' "$PWD" "$PDK_ROOT" "$PDK"
    env -u DISPLAY /usr/local/bin/xschem --version
    /usr/local/bin/ngspice --version
    /usr/local/bin/magic --version
    python3 --version
    cat "$PDK_ROOT/$PDK/.config/nodeinfo.json"
    readlink -f "$PDK_ROOT/$PDK"
    uname -a
} > herramientas_pdk.log 2>&1
sha256sum "$project"/diseno/* "$project"/layout_fuente/*.mag "$project"/scripts/* \
  "$project"/referencias/{bench_dff.py,design_dff.py,layout_dff.py,sky130_tt_jk.inc} \
  "$PDK_ROOT/$PDK/libs.tech/magic/"sky130A.{tech,magicrc} \
  "$PDK_ROOT/$PDK/libs.tech/netgen/sky130A_setup.tcl" > SHA256_ENTRADAS.txt
