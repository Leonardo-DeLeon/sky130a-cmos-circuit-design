#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
PDKPATH=/usr/local/share/pdk/sky130A
export SPICE_USERINIT="$PWD/.spiceinit"
ulimit -n 1024
mkdir -p logs resultados simulaciones
xschem --rcfile xschemrc -n -s -x -q -o "$PWD" -N espejo_corriente.spice espejo_corriente.sch > logs/espejo_corriente_xschem.log 2>&1
python3 -c 'from pathlib import Path; import re; p=Path("espejo_corriente.spice"); p.write_text(re.sub(r"^\*\*\.(subckt|ends)",r".\1",p.read_text(),flags=re.M))'
for name in tb_espejo_corriente tb_espejo_corriente_1a2 tb_espejo_corriente_1a2_dedos; do
  xschem --rcfile xschemrc -n -s -x -q -o "$PWD" -N "$name.spice" "$name.sch" > "logs/$name-netlist.log" 2>&1
done
magic -dnull -noconsole -rcfile "$PDKPATH/libs.tech/magic/sky130A.magicrc" scripts/verificar.tcl > logs/magic.log 2>&1
netgen -batch lvs 'espejo_corriente_extraido.spice espejo_corriente' 'espejo_corriente.spice espejo_corriente' "$PDKPATH/libs.tech/netgen/sky130A_setup.tcl" logs/lvs.out > logs/netgen.log 2>&1
python3 -c 'from pathlib import Path; assert "DRC_COUNT=0" in Path("logs/magic.log").read_text(); s=Path("logs/lvs.out").read_text(); assert "Circuits match uniquely." in s and "Property errors were found" not in s; print("MAG: DRC=0, LVS MATCH")'
python3 verificar_exportacion.py
