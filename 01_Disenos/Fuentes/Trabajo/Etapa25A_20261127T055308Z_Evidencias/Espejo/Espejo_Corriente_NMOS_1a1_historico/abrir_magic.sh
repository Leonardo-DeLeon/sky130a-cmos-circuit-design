#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
exec magic -rcfile /usr/local/share/pdk/sky130A/libs.tech/magic/sky130A.magicrc espejo_corriente.mag
