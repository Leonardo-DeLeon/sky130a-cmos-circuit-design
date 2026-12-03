#!/usr/bin/env bash
set -euo pipefail
banco_dir=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)
unidad_dir=$(cd -- "$banco_dir/../.." && pwd)
cd "$unidad_dir"
sha256sum --quiet --strict -c SHA256_BANCOS.txt
exec python3 -B "$unidad_dir/Herramientas/ejecutar.py" 11
