#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export SPICE_USERINIT="$PWD/.spiceinit"
exec xschem --rcfile xschemrc "${1:-tb_espejo_corriente.sch}"
