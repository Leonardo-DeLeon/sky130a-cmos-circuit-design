#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export SPICE_USERINIT="$PWD/.spiceinit"
: > operating_mos.txt
xschem --rcfile /usr/local/share/pdk/sky130A/libs.tech/xschem/xschemrc -n -s -q -x -o "$PWD" OPAMP_1STAGE_TEST.sch > netlist.log 2>&1
ngspice -b -o simulation.log OPAMP_1STAGE_TEST.spice
python3 ../analizar.py OPAMP_1STAGE
