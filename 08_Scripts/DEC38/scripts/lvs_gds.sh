#!/usr/bin/env bash
set -eu
export PDK_ROOT=${PDK_ROOT:-/usr/local/share/pdk} PDK=${PDK:-sky130A}
scripts=$(cd "$(dirname "$0")" && pwd)
cd "$1"
physical=$2
setup=$PDK_ROOT/$PDK/libs.tech/netgen/sky130A_setup.tcl
for cell in PREDEC_AB DEC38; do
    if "${SKY130_NETGEN:-netgen}" -batch lvs "$physical/${cell}_lvs.spice $cell" "$cell.spice $cell" "$setup"         "${cell}_lvs.out" > "${cell}_netgen.log" 2>&1; then code=0; else code=$?; fi
    printf 'Netgen %s exit=%s\n' "$cell" "$code" | tee -a codigos.txt
    test "$code" -eq 0
    grep -Fx 'Final result: Circuits match uniquely.' "${cell}_lvs.out"
done
cd "$physical"
rc=$PDK_ROOT/$PDK/libs.tech/magic/sky130A.magicrc
if "${SKY130_MAGIC:-magic}" -dnull -noconsole -rcfile "$rc" "$scripts/gds.tcl" > gds.log 2>&1; then code=0; else code=$?; fi
printf 'Magic GDSII exit=%s\n' "$code" | tee -a ../codigos.txt
test "$code" -eq 0
sha256sum PREDEC_AB.gds DEC38.gds > SHA256_GDS.txt
