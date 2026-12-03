#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export SPICE_USERINIT="$PWD/.spiceinit"
ulimit -n 1024
python3 -u simular.py
if python3 -c 'import numpy, matplotlib' 2>/dev/null; then
  python3 documentar.py
elif [ -x @WINDOWS_HISTORICO@/AppData/Local/Programs/Python/Python313/python.exe ]; then
  @WINDOWS_HISTORICO@/AppData/Local/Programs/Python/Python313/python.exe "$(wslpath -w "$PWD/documentar.py")"
else
  echo 'Datos completos. Para regenerar graficas: python documentar.py con numpy y matplotlib.'
fi
