# Espejo de corriente NMOS — SKY130A

Diseño nominal: dos `sky130_fd_pr__nfet_01v8`, W=4 µm, L=2 µm, IREF=20 µA, alimentación=1.8 V. La salida es un sumidero: ID2 entra por el drenador de M2.

**Verificado:** DRC de Magic=0, LVS MATCH, simulación eléctrica pre/post-layout y lectura en KLayout. A VOUT=0.9 V, TT y 27 °C: ID2=20.055 µA. Consulta `INFORME.md` para condiciones, curvas, variantes 1:2 y límites de la verificación.

## Archivos principales

| Archivo | Uso |
|---|---|
| `espejo_corriente.sch` | Circuito editable de Xschem, relación 1:1 |
| `espejo_corriente.sym` | Símbolo jerárquico con puertos IREF, ID2 y GND |
| `tb_espejo_corriente.sch` | Banco independiente con IREF, VDD y VOUT |
| `espejo_corriente.mag` | Layout editable de Magic |
| `espejo_corriente.gds` | GDSII final, comprobado en KLayout |
| `espejo_corriente.spice` | Netlist generado por Xschem |
| `espejo_corriente_extraido.spice` | Netlist de extracción para LVS |
| `espejo_corriente_post.spice` | Extracción con capacitancias de interconexión |
| `espejo_corriente_1a2*.sch` | Variantes eléctricas de 1:2, un dedo de 8 µm y dos dedos de 4 µm |
| `tb_espejo_corriente_1a2*.sch` | Bancos de las variantes |
| `simulaciones/` | Netlists ejecutados por Ngspice |
| `resultados/` | Datos numéricos, gráficas, vistas e inventario |
| `logs/` | Evidencias DRC, LVS y simulaciones |
| `tecnologia/` | Archivos de tecnología/capas de KLayout copiados del PDK |

## Abrir en Ubuntu

La actividad está integrada en el menú de Ubuntu:

```text
compuertas
  4) Circuitos analogicos SKY130
    4) Espejo de corriente NMOS
```

Su submenú permite abrir el esquema o banco en Xschem, el layout en Magic, el GDS en KLayout, ejecutar simulaciones y DRC/LVS, abrir las variantes 1:2 y leer los documentos. Si `compuertas` ya estaba abierto al instalar esta opción, sal con `0` y vuelve a ejecutarlo.

El menú apunta a esta carpeta en la unidad C montada en Ubuntu; no se duplicaron los archivos del circuito. Si mueves la carpeta, actualiza `ESPEJO_DIR` en `@PERFIL_HISTORICO@/.local/bin/compuertas`. El respaldo del lanzador anterior y las comprobaciones de integración están en `integracion_compuertas/`.

Desde una terminal de Ubuntu:

```bash
cd @WINDOWS_HISTORICO@/Espejo_Corriente_NMOS
bash abrir_xschem.sh
```

Esto abre el banco de pruebas. Para abrir únicamente los dos transistores:

```bash
bash abrir_xschem.sh espejo_corriente.sch
```

En Xschem, genera el netlist y ejecuta la simulación del banco. La gráfica muestra IOUT positiva mediante `-i(VOUT)`: Ngspice define la corriente de la fuente VOUT con el signo contrario al sumidero. El archivo `resultados/tb_interactivo_dc.txt` se actualiza al ejecutar el banco.

Para Magic:

```bash
bash abrir_magic.sh
```

El lanzamiento usa explícitamente `sky130A.magicrc`. No abras el layout con una tecnología genérica.

## Repetir las verificaciones y simulaciones

```bash
bash verificar.sh
bash simular.sh
```

`verificar.sh` regenera los netlists desde los esquemáticos actuales, ejecuta Magic y Netgen, comprueba los resultados y repite DRC/LVS después de reimportar el GDS. Se detiene si fallan las comprobaciones.

`simular.sh` realiza OP, DC de 0 a 1.8 V, IREF de 5/10/20/40/80 µA, las dos variantes 1:2, post-layout y esquinas adicionales. También ensaya el escalón transitorio. Produce `op.csv`, `op.json` y archivos de tres columnas `*_dc.txt`/`*_tran.txt`. Se ejecuta desde la raíz del proyecto para resolver correctamente las rutas de resultados.

Las gráficas se regeneran con `documentar.py`. En el entorno encontrado se utiliza Python 3.13 de Windows con NumPy/Matplotlib; Ubuntu no tenía Matplotlib. El lanzador usa Python de Ubuntu si esas bibliotecas están disponibles y, en caso contrario, el Python de Windows identificado.

Para ejecutar un caso concreto sin repetir todos:

```bash
export SPICE_USERINIT="$PWD/.spiceinit"
ngspice -b simulaciones/pre_20u.spice
```

Los bancos automatizados incorporan una copia del subcircuito generado/extractado al prepararlos. Si cambias el esquema o layout, ejecuta primero `verificar.sh` y luego `simular.sh`; no reutilices un banco antiguo esperando que cambie automáticamente.

## Abrir el GDS en KLayout (Windows)

Abre KLayout y carga `espejo_corriente.gds`. Para interpretar las capas, carga `tecnologia/sky130A.lyt` como tecnología y `tecnologia/sky130A.lyp` como propiedades de capas. La tecnología y su `.lyp` deben permanecer juntos.

También puedes ejecutar en PowerShell, desde esta carpeta:

```powershell
& "$env:APPDATA/KLayout/klayout_app.exe" -nc -r "$PWD/scripts/abrir_klayout.py"
```

Este script registra la tecnología local, abre el GDS, comprueba dos intersecciones difusión/poly y las capas principales, y guarda `resultados/layout_klayout.png` y `resultados/klayout.json`. Si aparece el diálogo inicial “Tip”, ciérralo para que continúe. La imagen entregada proviene del visor real de KLayout.

Para mantener una ventana interactiva abierta:

```powershell
& "$env:APPDATA/KLayout/klayout_app.exe" -nc -l "$PWD/tecnologia/sky130A.lyp" "$PWD/espejo_corriente.gds"
```

## Dependencias y límites

El PDK no se duplica dentro del proyecto. Se utiliza `/usr/local/share/pdk/sky130A`. Si lo mueves a otro equipo, ajusta esa ruta en `xschemrc`, bancos y scripts. `resultados/entorno.json` identifica versiones y revisiones.

El layout físico entregado es 1:1. Las variantes 1:2 se verificaron eléctricamente; no tienen layout ni LVS propio. La extracción post-layout incluye capacitancias y geometrías de difusión, pero no una red distribuida de resistencias. DRC/LVS se refieren a esta celda y los decks instalados; no constituyen el signoff de un chip completo.

`crear_proyecto.py` conserva la receta inicial de construcción y sobrescribe los archivos base si se ejecuta; no es necesario ejecutarlo para usar o verificar la entrega. `preparar_variantes.py` genera las variantes a partir de la celda principal y comprueba sus parámetros contra los bancos simulados. Conserva tus cambios antes de regenerar.
