#!/usr/bin/env bash
# Actividad independiente; compuertas llama este menu desde Circuitos analogicos.
cd -- "$(dirname -- "${BASH_SOURCE[0]}")" || exit 1

ejecutar_actividad() {
    local estado
    printf '\n'
    "$@"
    estado=$?
    if (( estado != 0 )); then
        printf '\nLa acción terminó con código %s. Revisa los mensajes anteriores.\n' "$estado" >&2
    fi
    return "$estado"
}

abrir_gds() {
    local klayout="${KLAYOUT_EXE:-klayout}"
    if [[ ! -x "$klayout" ]]; then
        printf 'No se encuentra KLayout: %s\n' "$klayout" >&2
        return 1
    fi
    printf 'Abriendo espejo_corriente.gds con las capas SKY130A.\n'
    printf 'Cierra KLayout para regresar al menú.\n'
    "$klayout" -nc -l "$(wslpath -w "$PWD/tecnologia/sky130A.lyp")" \
        "$(wslpath -w "$PWD/espejo_corriente.gds")"
}

ver_documento() {
    if command -v less >/dev/null 2>&1; then
        printf 'Pulsa q para volver al menú.\n'
        less -- "$1"
    else
        cat -- "$1"
    fi
}

while true; do
    printf '\n=== Espejo de corriente NMOS — SKY130A ===\n'
    printf ' 1) Xschem: esquemático 1:1\n'
    printf ' 2) Xschem: banco de pruebas 1:1\n'
    printf ' 3) Magic: layout editable\n'
    printf ' 4) KLayout: abrir GDSII\n'
    printf ' 5) Ejecutar simulaciones y generar gráficas\n'
    printf ' 6) Ejecutar DRC, LVS y exportación GDSII\n'
    printf ' 7) Xschem: prueba 1:2, un dedo de 8 um\n'
    printf ' 8) Xschem: prueba 1:2, dos dedos de 4 um\n'
    printf ' 9) Leer informe técnico\n'
    printf '10) Leer instrucciones de uso\n'
    printf ' 0) Volver a circuitos analógicos\n'
    read -r -p 'Elige una opción: ' opcion || break
    case "$opcion" in
        1) ejecutar_actividad bash abrir_xschem.sh espejo_corriente.sch ;;
        2) ejecutar_actividad bash abrir_xschem.sh tb_espejo_corriente.sch ;;
        3) ejecutar_actividad bash abrir_magic.sh ;;
        4) ejecutar_actividad abrir_gds ;;
        5) ejecutar_actividad bash simular.sh ;;
        6) ejecutar_actividad bash verificar.sh ;;
        7) ejecutar_actividad bash abrir_xschem.sh tb_espejo_corriente_1a2.sch ;;
        8) ejecutar_actividad bash abrir_xschem.sh tb_espejo_corriente_1a2_dedos.sch ;;
        9) ejecutar_actividad ver_documento INFORME.md ;;
        10) ejecutar_actividad ver_documento LEEME.md ;;
        0) break ;;
        *) printf 'Opción inválida.\n' ;;
    esac
done
