#!/usr/bin/env bash
set -euo pipefail
base=$(cd "$(dirname "$0")" && pwd)
if [[ $# -ne 4 ]]; then
    printf 'Uso: %s DIRECTORIO_ABSOLUTO CPYTHON312 CPYTHON313 DIRECTORIO_RUEDAS\n' "$0" >&2
    exit 2
fi
target=$1
[[ "$target" = /* && ! -e "$target/graficas" && ! -e "$target/gds" ]]
set -x
env -u PYTHONPATH -u PYTHONHOME "$2" -I -c 'import sys; assert sys.version_info[:2] == (3, 12)'
env -u PYTHONPATH -u PYTHONHOME "$3" -I -c 'import sys; assert sys.version_info[:2] == (3, 13)'
mkdir -p "$target"
env -u PYTHONPATH -u PYTHONHOME "$2" -I -m venv "$target/graficas"
env -u PYTHONPATH -u PYTHONHOME "$3" -I -m venv "$target/gds"
"$target/graficas/bin/python" -I -m pip --disable-pip-version-check install --no-index --find-links "$4" -r "$base/requirements-graficas.txt"
"$target/gds/bin/python" -I -m pip --disable-pip-version-check install --no-index --find-links "$4" -r "$base/requirements-gds.txt"
"$target/graficas/bin/python" -I -m pip check
"$target/gds/bin/python" -I -m pip check
