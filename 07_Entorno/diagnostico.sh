#!/usr/bin/env bash
set -uo pipefail
source "$(dirname "$0")/activar.sh" "${1:-}"
status=0
printf 'PDK_ROOT=%s PDK=%s\n' "$PDK_ROOT" "$PDK"
for tool in XSCHEM NGSPICE MAGIC NETGEN; do
    var=SKY130_$tool
    path=${!var}
    if [[ -x "$path" ]]; then
        printf '%s=%s\n' "$tool" "$path"
        sha256sum "$path"
        case "$tool" in
            XSCHEM) "$path" -x -v ;;
            NGSPICE|MAGIC) "$path" --version ;;
            NETGEN) "$path" -batch </dev/null ;;
        esac
    else
        printf 'Falta %s\n' "$tool"; status=1
    fi
done
for file in xschem/xschemrc ngspice/sky130.lib.spice magic/sky130A.magicrc magic/sky130A.tech netgen/sky130A_setup.tcl klayout/tech/sky130A.lyp; do
    sha256sum "$PDK_ROOT/$PDK/libs.tech/$file" || status=1
done
pdk_metadata="$PDK_ROOT/$PDK/.config/nodeinfo.json"
[[ ! -r "$pdk_metadata" ]] || cat "$pdk_metadata"
"$SKY130_PYTHON" -VV || status=1
"$SKY130_MPL_PYTHON" -I -c 'import sys, numpy, matplotlib; print(sys.version, sys.prefix, numpy.__version__, matplotlib.__version__)' || status=1
"$SKY130_KLAYOUT_PYTHON" -I -c 'import sys, klayout.db, klayout.lay; print(sys.version, sys.prefix, klayout.db.__version__)' || status=1
printf 'KLayout GUI opcional = %s\n' "${KLAYOUT_EXE:-$(command -v klayout || true)}"
printf 'wslpath = %s\n' "$(command -v wslpath || true)"
exit "$status"
