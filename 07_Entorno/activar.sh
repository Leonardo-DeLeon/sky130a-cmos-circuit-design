# Cargar con: source 07_Entorno/activar.sh [directorio del entorno]
sky130_root=$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)
sky130_env=${1:-${SKY130_ENV:-"$sky130_root/.entorno-local"}}
export PDK_ROOT="${PDK_ROOT:-/usr/local/share/pdk}" PDK=sky130A
export SKY130_PYTHON="${SKY130_PYTHON:-$(command -v python3)}"
export SKY130_MPL_PYTHON="${SKY130_MPL_PYTHON:-"$sky130_env/graficas/bin/python"}"
export SKY130_KLAYOUT_PYTHON="${SKY130_KLAYOUT_PYTHON:-"$sky130_env/gds/bin/python"}"
export SKY130_RUNS="${SKY130_RUNS:-"$sky130_root/02_Simulaciones/Corridas"}"
export PYTHONNOUSERSITE=1 PYTHONDONTWRITEBYTECODE=1 MPLBACKEND=Agg
unset PYTHONPATH PYTHONHOME
for sky130_tool in XSCHEM NGSPICE MAGIC NETGEN; do
    sky130_var="SKY130_${sky130_tool}"
    sky130_path=/usr/local/bin/${sky130_tool,,}
    [[ -x "$sky130_path" ]] || sky130_path=$(command -v "${sky130_tool,,}" || true)
    export "$sky130_var=${!sky130_var:-$sky130_path}"
done
unset sky130_tool sky130_var sky130_path sky130_root sky130_env
