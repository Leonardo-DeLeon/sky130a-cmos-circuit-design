#!/usr/bin/env bash
set -eu
export PDK_ROOT=/usr/local/share/pdk PDK=sky130A
scripts=$(cd "$(dirname "$0")" && pwd)
cd "$1"
phy=$2
setup=$PDK_ROOT/$PDK/libs.tech/netgen/sky130A_setup.tcl
if /usr/local/bin/netgen -batch lvs "$phy/FULL_ADDER_lvs.spice FULL_ADDER" 'FULL_ADDER.spice FULL_ADDER' \
    "$setup" FULL_ADDER_lvs.out > FULL_ADDER_netgen.log 2>&1; then code=0; else code=$?; fi
printf 'Netgen FULL_ADDER exit=%s\n' "$code" | tee -a codigos.txt
test "$code" -eq 0
grep -Fx 'Final result: Circuits match uniquely.' FULL_ADDER_lvs.out
cd "$phy"
rc=$PDK_ROOT/$PDK/libs.tech/magic/sky130A.magicrc
if /usr/local/bin/magic -dnull -noconsole -rcfile "$rc" "$scripts/gds.tcl" > gds.log 2>&1; then code=0; else code=$?; fi
printf 'Magic GDSII exit=%s\n' "$code" | tee -a ../codigos.txt
test "$code" -eq 0
sha256sum FULL_ADDER.gds > SHA256_GDS.txt
