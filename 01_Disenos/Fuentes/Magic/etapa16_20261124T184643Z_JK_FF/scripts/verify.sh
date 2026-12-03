#!/usr/bin/env bash
set -euo pipefail
export PDK_ROOT=/usr/local/share/pdk PDK=sky130A
project=$(cd "$(dirname "$0")/.." && pwd)
cd "$project"
main=$(realpath "$1")
second=$(realpath "$2")
backup=$(cat referencias/RUTA_RESPALDO.txt)
(cd "$backup" && sha256sum --quiet -c SHA256_ORIGINALES.txt)
sha256sum --quiet -c referencias/SHA256_MODELOS_TT.txt
sha256sum --quiet -c referencias/SHA256_MODELOS_TT_JK.txt
for run in "$main" "$second"; do
    test -s "$run/herramientas_pdk.log"
    (cd "$run" && sha256sum --quiet -c SHA256_ENTRADAS.txt)
    for mode in pre post; do
        out="$run/$mode"
        for name in functional startup rutas_jk toggle_largo; do
            grep -qx 0 "$out/$name/exit.txt"
            gzip -t "$out/$name/ondas.tsv.gz"
        done
        if [[ "$run" == "$second" && -s "$out/limites_independientes.csv" ]] &&
            [[ ! -s "$out/barridos.csv" ]]; then
            set_dir="$out/limites_independientes"
            test "$(wc -l < "$out/limites_independientes.csv")" -eq 25
            expected=12
        else
            set_dir="$out/temporal_klu"
            test "$(wc -l < "$out/barridos.csv")" -eq 269
            expected=36
        fi
        test "$(find "$set_dir" -mindepth 2 -maxdepth 2 -name exit.txt | wc -l)" -eq "$expected"
        while IFS= read -r -d '' code; do
            grep -qx 0 "$code"
            gzip -t "${code%/*}/ondas.tsv.gz"
        done < <(find "$set_dir" -name exit.txt -print0)
        grep -qx 0 "$out/dc/exit.txt"
        test "$(wc -l < "$out/dc/polarizacion.csv")" -eq 9
        test "$(wc -l < "$out/captura.csv")" -eq 18
        test "$(wc -l < "$out/retardos_jk.csv")" -eq 5
        test "$(wc -l < "$out/toggle_65ns.csv")" -eq 4
    done
done
for case in pre/arranque_indeterminado_sparse post/arranque_toggle_set; do
    grep -qx 0 "$main/$case/exit.txt"
    gzip -t "$main/$case/ondas.tsv.gz"
    test "$(wc -l < "$main/$case/captura.csv")" -eq 2
done
python3 -B scripts/compare.py "$main" "$second"
printf 'Verificación de entrega terminada en %s\n' "$(date -u --iso-8601=seconds)"
