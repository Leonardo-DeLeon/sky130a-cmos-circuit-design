# Instalación de la entrega SKY130A

Trabaja desde la raíz de esta copia navegable en el sistema de archivos de Linux o WSL2. Comprueba el manifiesto antes de configurar la ejecución.

~~~bash
sha256sum --strict --quiet -c 05_Manifiestos/SHA256SUMS_ETAPA_31.txt
~~~

Para una copia descargada de `v1.0.0`, verifica `05_Manifiestos/SHA256SUMS_PUBLICACION.txt` desde la raíz de esa copia. [Notas de la versión](../09_Publicacion/NOTAS_RELEASE.md)

La consulta de informes requiere herramientas para Markdown y CSV. El visor de terminal requiere Python 3.8 o posterior. Para capturar, netlistar, simular y consultar layout instala Xschem, Ngspice, Magic y Netgen. Usa una instalación SKY130A preparada con open_pdks 1.0.607, commit `1fa8856ba7699464219b3c76b5345153ae191149`, con tecnología METAL5, MIM y REDISTRIBUTION. Para cotejar una instalación, compara sus archivos con los manifiestos de `08_Scripts/Act*/SHA256_PDK_PORTABLE.txt`. El PDK y los binarios EDA se obtienen por separado.
[open_pdks](https://github.com/RTimothyEdwards/open_pdks) · [Xschem](https://xschem.sourceforge.io/stefan/index.html) · [Ngspice](https://ngspice.sourceforge.io/download.html) · [Magic](https://github.com/RTimothyEdwards/magic) · [Netgen](https://github.com/RTimothyEdwards/netgen)

~~~bash
export PDK_ROOT=/usr/local/share/pdk
export PDK=sky130A
# Opcional, apunta KLAYOUT_EXE a la instalación local de KLayout.
./circuitos --comprobar
./circuitos --inventario
~~~

Puedes definir `SKY130_XSCHEM`, `SKY130_NGSPICE`, `SKY130_MAGIC` y `SKY130_NETGEN` con las rutas absolutas de instalaciones alternativas. `PDK_ROOT` contiene el directorio `sky130A`. Xschem, Magic y el trazado interactivo Ngspice usan un display X accesible. En Windows instala KLayout 0.30.12 o una versión compatible y verifica `wslpath -w "$PWD"` y `cmd.exe /c ver`; el visor usa `-ne -nc`. En Linux puedes usar KLayout en PATH o definir `KLAYOUT_EXE`. La API Python y el visor de Windows son comprobaciones distintas. [KLayout](https://www.klayout.de/build.html)

## CPython y dependencias de análisis

Los intérpretes y las ruedas de instalación offline se suministran por separado. En este equipo se pueden reutilizar las copias verificadas en `Entorno_local/interpretes` y `Entorno_local/ruedas` de la Etapa 25D. En otro equipo compatible, consigue los intérpretes exactos con `uv` instalado para tu usuario o descarga las distribuciones `install_only` de Python Build Standalone para Linux x86_64 GNU y extráelas en directorios separados. Verifica la descarga con las sumas del proveedor. Si la distribución precompilada no está disponible, compila CPython de las fuentes oficiales a un prefijo de usuario con soporte para `venv` y `ensurepip`.
[uv](https://docs.astral.sh/uv/guides/install-python/) · [Distribuciones independientes](https://github.com/astral-sh/python-build-standalone/releases) · [Fuentes CPython](https://www.python.org/downloads/source/)

Realiza las descargas desde un equipo con red y con la misma arquitectura Linux. La lista fijada está en `07_Entorno`. Conserva las ruedas junto con los intérpretes para una instalación posterior sin red.

~~~bash
uv python install 3.12.12 3.13.18
py312="$(uv python find --managed-python 3.12.12)"
py313="$(uv python find --managed-python 3.13.18)"
"$py312" -VV
"$py313" -VV
ruedas="$PWD/../Ruedas SKY130A"
mkdir -p "$ruedas"
"$py312" -m pip download --only-binary=:all: -d "$ruedas" -r 07_Entorno/requirements-graficas.txt
"$py313" -m pip download --only-binary=:all: -d "$ruedas" -r 07_Entorno/requirements-gds.txt
entorno="$PWD/../Entorno SKY130A"
bash 07_Entorno/configurar.sh "$entorno" "$py312" "$py313" "$ruedas"
source 07_Entorno/activar.sh "$entorno"
bash 07_Entorno/diagnostico.sh "$entorno"
~~~

Para trabajar offline comienza con copias locales de `py312`, `py313` y la carpeta de ruedas y ejecuta desde `configurar.sh`. El entorno comprobado usa ruedas Linux x86_64 y glibc 2.31. Algunas ruedas verificadas en 25D son reconstrucciones locales de distribuciones ya instaladas. Las ruedas del proveedor pueden tener huellas distintas. Para repetir el entorno local por bytes usa el [manifiesto de ruedas](Registros/SHA256_RUEDAS_LOCALES.txt) y las copias verificadas. En una descarga nueva registra sus huellas y vuelve a ejecutar el diagnóstico. [Descarga de ruedas con pip](https://pip.pypa.io/en/latest/cli/pip_download/)

Si un KLayout compatible está disponible como aplicación nativa, la inspección visual del GDSII no requiere el entorno de la API. Los scripts de análisis y renderizado usan sus entornos seleccionados con `SKY130_MPL_PYTHON` y `SKY130_KLAYOUT_PYTHON`.
