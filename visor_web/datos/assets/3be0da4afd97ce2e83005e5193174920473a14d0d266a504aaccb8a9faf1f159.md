# Etapa 16 · Flip-Flop JK CMOS con SKY130A

**COMPLETA · Actividad 19.** El JK de flanco ascendente pasó la función, los barridos temporales, DRC, LVS e inspección en KLayout. El cotejo independiente confirmó los resultados nominales y los 24 puntos junto a los límites en cada modelo. [Matriz](MATRIZ.md) · [Requisitos](referencias/PDF_actividad19.md) · Incidencias (referencia histórica)

[Esquemático](diseno/JK_FF.sch) · [Símbolo](diseno/JK_FF.sym) · [Banco](diseno/TB_JK_FF.sch) · [Layout](20261124T184815Z_principal/fisico/JK_FF.mag) · [GDSII](20261124T184815Z_principal/fisico/JK_FF.gds) · [LVS](20261124T184815Z_principal/JK_FF_lvs.out) · [KLayout](20261124T184815Z_principal/fisico/JK_FF_klayout_principal.json)

El JK captura en flanco ascendente a través de `D = (J AND Qbar) OR ((NOT K) AND Q)`. Q y Qbar son los terminales del latch esclavo de DFF_MS. En las corridas nominales a TT, 1.8 V, 27 °C y 10 fF por salida pasaron los 17 flancos y las ocho filas de la tabla característica. En los seis toggles consecutivos se observó un solo cruce a 0.90 V en cada salida por subida del reloj. [Pre](20261124T184815Z_principal/pre/captura.csv) · [Post](20261124T184815Z_principal/post/captura.csv)

## Arquitectura y excitación

El esquemático y el layout instancian un DFF_MS completo, dos AND2_COMPACT, una OR2 y una INV. `xNotK` genera KB, `xSetTerm` obtiene J·Qbar y `xHoldTerm` obtiene KB·Q. `xNext` entrega D_JK al maestro de `xState`. Q y Qbar son a la vez los terminales externos del esclavo y los orígenes de la realimentación. Los siete puertos son J, K, CLK, Q, Qbar, VDD y GND. Las copias de DFF_MS, sus subceldas y las compuertas conservan la revisión autorizada. [Referencia de Xschem](20261124T184815Z_principal/JK_FF.spice) · [Cotejo de dependencias](referencias/reutilizacion.log) · [Revisión DFF_MS de la Etapa 15](../etapa15_20261124T164531Z_DFF_MS/INFORME.md)

| Q actual | Q siguiente | J | K | Operaciones verificadas |
|---:|---:|---:|---:|---|
| 0 | 0 | 0 | X | HOLD o RESET |
| 0 | 1 | 1 | X | SET o TOGGLE |
| 1 | 0 | X | 1 | RESET o TOGGLE |
| 1 | 1 | X | 0 | HOLD o SET |

X indica que se ensayaron los dos valores de la entrada indiferente. Se evaluaron las ocho combinaciones de J, K y Q previo después de la primera captura. Los 17 bits esperados y observados en ambos modelos fueron `0 0 1 1 0 1 0 1 0 1 0 1 1 0 0 1 1`.

## Verificación eléctrica nominal

Se fijaron SKY130A TT, VDD=1.8 V, 27 °C y 10 fF en cada salida, con flancos PWL de 100 ps, `reltol=1e-5`, `abstol=1e-13` y `vntol=1e-7`. Se usaron 0.90 V para los cruces y 0.54/1.26 V para las bandas de nivel. El banco nominal limita el paso a 5 ps y usa fases de 13 ns. Los cambios de J y K en HIGH y LOW incluyen perturbaciones durante la retención y a 0.20 ns de una bajada. Cada cambio esperado de bit exige un cruce en cada salida dentro de los 10 ns posteriores a la subida y el par estable hasta la próxima captura. Los ciclos de retención exigen cero cruces. Los 10 ns son el criterio del banco. [Banco de adquisición](20261124T184815Z_principal/post/functional/TB.spice) · Estímulos (referencia histórica) · [Ondas](20261124T184815Z_principal/secuencia_pre_post.svg)

La comprobación de polarización `.op` recorrió las ocho combinaciones J/K/CLK. Verificó las habilitaciones estáticas y la ecuación D_JK cuando Q y Qbar resolvieron un estado válido. El solver obtuvo QM≈0.815 V en los puntos pre-layout con el maestro cerrado. En post-layout obtuvo Q≈Qbar≈0.814 V con J=K=1 y CLK=0. Las capturas transitorias desde SET y RESET comprobaron la recuperación del JK. Polarización pre (referencia histórica) · Polarización post (referencia histórica)

Se aplicó además una rampa VDD de 0 a 1.8 V en 5 ns. SET y RESET se ensayaron por separado sin imponer tensiones iniciales de Q/Qbar mediante `.ic`, `.nodeset` o UIC. La primera subida válida estableció el par ordenado y la segunda lo conservó. El estado previo dependió del modelo y no forma parte de la interfaz garantizada. [Arranque pre](20261124T184815Z_principal/pre/arranque.csv) · [Arranque post](20261124T184815Z_principal/post/arranque.csv) · [Gráfica](20261124T184815Z_principal/arranque_pre_post.svg)

El arranque con alimentación fija también produjo un punto metaestable en dos ensayos exploratorios SPARSE. En una repetición dirigida pre-layout, Q y Qbar partieron en 0.8146 V. El primer flanco resolvió 0/1 y el segundo, con J=1 y K=0 sostenidos, estableció 1/0. La prueba RC complementaria inició con J=K=1, aplicó SET antes del primer flanco y conservó 1/0 en el segundo. En el cotejo exploratorio concordaron las clasificaciones de los 162 casos que inicializaron correctamente con ambos esquemas numéricos. Los otros dos se conservaron como evidencia de arranque indeterminado y el barrido KLU verificó la inicialización de todos sus puntos. Cotejo SPARSE/KLU (referencia histórica) · Recuperación dirigida pre (referencia histórica) · Recuperación post (referencia histórica)

| Medida nominal, ns | Pre-layout | Post-layout RC |
|---|---:|---:|
| CLK↑ → Q↑ | 0.786–0.787 | 3.979–3.982 |
| CLK↑ → Q↓ | 0.420 | 2.054–2.055 |
| CLK↑ → Qbar↑ | 0.787 | 4.062–4.064 |
| CLK↑ → Qbar↓ | 0.420 | 2.107 |
| Peor asentamiento a bandas de Q y Qbar | 0.948 | 4.813 |
| Qbar↑ → AND2 → OR2 → D↑, toggle | 0.203 | 0.697 |
| Qbar↓ → AND2 → OR2 → D↓, toggle | 0.215 | 0.542 |
| Separación mínima EN_M/EN_S por subida | 0.193 | 1.141 |
| Separación mínima EN_M/EN_S por bajada | 0.149 | 1.187 |
| Separación mínima de max(S,R) por subida | 0.205 | 1.317 |
| Separación mínima de max(S,R) por bajada | 0.193 | 1.473 |

DFF_MS conserva seis inversores que generan DLY6. Las fases `EN_M=NOT(CLK OR DLY6)` y `EN_S=CLK AND DLY6` se midieron en las habilitaciones y por separado sobre `max(S,R)` de cada latch, con umbral de 0.54 V. Los mandos de maestro y esclavo en cada par conservaron separación positiva. [Fases pre](20261124T184815Z_principal/pre/fases.csv) · [Fases post](20261124T184815Z_principal/post/fases.csv) · [Gráfica](20261124T184815Z_principal/fases_pre_post.svg)

En los ciclos 7 a 12, J=K=1 permanece aplicado y D_JK invierte después de Qbar. La siguiente captura ocurre tras abrir el maestro en LOW. Durante cada HIGH se observó una inversión por salida, sin reinversión ni cruces en la bajada. SET desde Q=0 causó un pulso bajo de D_JK de 0.350 ns pre y 2.022 ns post, medido a 0.90 V. Qbar cae antes de que la rama de Q sostenga D_JK. El pulso se produce después del cierre del maestro y todas las capturas de SET tienen exactamente un cruce por salida. [Toggle](20261124T184815Z_principal/toggle_pre_post.svg) · [Detalle de SET](20261124T184815Z_principal/glitch_SET_pre_post.svg) · [Pulsos extraídos](20261124T184815Z_principal/post/pulsos_internos.csv)

El banco de estrés dejó J=K=1 durante tres pulsos HIGH de 65 ns. Q alternó 1, 0 y 1 con un cruce por salida en cada ciclo. Otro banco mantuvo un estado conocido mientras estimulaba ambas polaridades de J y K. Q y Qbar conservaron el par esperado y D_JK respondió por la ruta seleccionada. Durante SET, el retardo de Q↑ al regreso de D_JK a HIGH caracteriza la segunda rama de realimentación. [Toggle largo pre](20261124T184815Z_principal/pre/toggle_65ns.csv) · [Toggle largo post](20261124T184815Z_principal/post/toggle_65ns.csv) · [Ramas de realimentación](20261124T184815Z_principal/post/realimentacion.csv)

| Trayectoria hasta D_JK | Flanco de entrada | Pre-layout, ns | Post-layout RC, ns |
|---|---|---:|---:|
| J → AND2 → OR2 | ↑ | 0.144 | 0.586 |
| J → AND2 → OR2 | ↓ | 0.186 | 0.409 |
| K → INV → AND2 → OR2 | ↑ | 0.183 | 0.474 |
| K → INV → AND2 → OR2 | ↓ | 0.179 | 0.746 |

## Caracterización temporal del JK completo

Se ejecutaron **268 transitorios por modelo** en la revisión principal. Hay 92 puntos de setup, 96 de hold y 40 por nivel de pulso. Cada banco establece el estado con un primer flanco y examina la captura siguiente a 52 ns. Se usa Q previo en 0 para hacer observable J con K=1, y Q previo en 1 para hacer observable K con J=0. En los pulsos se aplica toggle después de inicializar el complemento del bit objetivo. Se verifican Q y Qbar desde la inicialización, se exige el número correcto de cruces en el flanco de prueba y se controla la retención hasta 73.95 ns. El banco utiliza KLU y un paso máximo de 20 ps con la biblioteca TT íntegra. [Bancos de temporización](scripts/bench.py) · [Pre-layout](20261124T184815Z_principal/pre/barridos.csv) · [Post-layout](20261124T184815Z_principal/post/barridos.csv)

Los intervalos indican **último fallo → primer punto válido** en la malla creciente, en ns. Setup mide desde el cruce a 0.90 V de J o K hasta CLK↑. Hold mide de CLK↑ al cruce de J o K. Los valores negativos de hold indican que un cambio externo previo al flanco aún conserva la captura bajo las condiciones ensayadas. Para HIGH y LOW se mide de cruce a cruce de CLK. En las doce series, todos los puntos ensayados posteriores al primer punto válido pasaron.

| Medida | Bit de captura | Pre-layout (ns) | Post-layout RC (ns) |
|---|---:|---:|---:|
| Setup J | 0 | 0.20 → 0.30 | 0.75 → 1.00 |
| Setup J | 1 | 0.15 → 0.20 | 1.00 → 1.25 |
| Setup K | 0 | 0.20 → 0.30 | 0.75 → 1.00 |
| Setup K | 1 | 0.20 → 0.30 | 1.25 → 1.50 |
| Hold J | 0 | −0.20 → −0.15 | −1.25 → −1.00 |
| Hold J | 1 | −0.30 → −0.20 | −1.00 → −0.75 |
| Hold K | 0 | −0.30 → −0.20 | −1.50 → −1.25 |
| Hold K | 1 | −0.30 → −0.20 | −1.00 → −0.75 |
| Ancho HIGH | 0 y 1 | 0.25 → 0.35 | 2.00 → 2.50 |
| Ancho LOW | 0 y 1 | 0.25 → 0.35 | 2.00 → 2.50 |

El primer punto válido más exigente de setup fue **1.50 ns**, para K al capturar 1 en post-layout RC. El primer ancho válido ensayado fue **2.50 ns** post para HIGH y LOW en ambas direcciones. Los intervalos están acotados por la resolución de la malla, la esquina nominal y la carga usada. El PDF no prescribe límites numéricos para el JK. [Límites comparados](20261124T184815Z_principal/comparacion_barridos.csv) · [Retardos por flanco](20261124T184815Z_principal/comparacion_flancos.csv) · Cotejo de pasos SPARSE y KLU (referencia histórica)

## Layout, extracción y comprobación física

La envolvente de JK_FF mide 167.880 × 54.475 µm. El ruteo superior conecta accesos de las subceldas mediante M3 y M4. Magic ejecutó `drc(full)` sobre JK_FF y sus siete tipos de subceldas. La extracción jerárquica obtiene los dispositivos para LVS sin parásitos. La extracción aplanada habilita resistencia distribuida, capacitancia y acoplamiento, con umbrales de salida R/C de cero. Contiene 86 MOS, 683 resistencias y 519 capacitancias. Colapsar la red resistiva recupera las 48 redes DC de la extracción jerárquica y preserva tamaño y conectividad de los transistores. Los 43 cuerpos PMOS llegan a VDD y los 43 NMOS a GND. Las capacitancias incidentes extraídas son 40.629 fF en Q y 46.341 fF en Qbar, antes de agregar 10 fF por salida. Incluyen acoplamientos. [DRC](20261124T184815Z_principal/fisico/drc.log) · [Dispositivos](20261124T184815Z_principal/fisico/JK_FF_lvs.spice) · [Netlist RC](20261124T184815Z_principal/fisico/JK_FF_RC.spice) · [Cotejo de topología](20261124T184815Z_principal/fisico/conectividad_rc.json)

Netgen comparó el JK completo con el setup SKY130A. Expandió INV e inver por la diferencia de nombre entre Magic y Xschem. Encontró coincidencia única de conectividad, dispositivos, propiedades y siete puertos. KLayout 0.30.12 confirmó una única celda superior JK_FF, los siete puertos M3, la jerarquía, 86 canales MOS y 23 taps por tipo. El XOR por capa y la comparación de instancias acreditaron la reutilización geométrica de DFF_MS y OR2, incluidas sus dependencias. El GDSII principal tiene SHA-256 `dfdae6041f01f55b0d26dff2b27e7e71e37e789e25af4c60718a891fd784cd84`. [LVS](20261124T184815Z_principal/JK_FF_lvs.out) · [Inventario](20261124T184815Z_principal/fisico/JK_FF_klayout_principal.json) · [Captura KLayout](20261124T184815Z_principal/fisico/JK_FF_klayout_principal.png)

## Reproducción y trazabilidad

Xschem 3.4.8RC generó de nuevo el netlist, Magic 8.3.681 regeneró la celda superior y sus extracciones, y Ngspice 47 repitió la función, la polarización, el arranque, el toggle de 65 ns, las fases y los retardos. Se repitieron **24 casos cerca de los límites en cada modelo**, el último punto fallido y el primero válido de las doce series temporales. Los barridos amplios de la segunda corrida se conservan como intentos. La repetición dirigida usó los mismos estímulos, el paso de 20 ps y los mismos criterios con los modelos TT del PDK correspondientes a los dos tipos de MOS usados. La equivalencia contra TT íntegro se corroboró con ocho casos RC y 3 978 muestras idénticas. [Cotejo independiente](cotejo_reproduccion.json) · Límites repetidos pre (referencia histórica) · Límites repetidos post (referencia histórica) · Equivalencia del subconjunto TT (referencia histórica)

La comparación conservó las clasificaciones y los retardos nominales. La diferencia máxima observada en las medidas post-layout comparadas fue de 0.00195 ps en el ensayo largo. Las conexiones, resistencias y capacitancias extraídas coincidieron. Netgen y KLayout confirmaron los siete puertos, los 86 MOS y la equivalencia de ambas corridas. Los dos GDSII coinciden al normalizar los campos de fecha de biblioteca y celda. LVS independiente (referencia histórica) · KLayout independiente (referencia histórica)

El directorio de respaldo preserva las entradas y sus huellas previas al trabajo. Se verificaron los manifiestos de DFF_MS, AND2, INV y OR2, incluidos los originales y las copias de las geometrías reutilizadas. El flujo usa `PDK_ROOT=/usr/local/share/pdk` y `PDK=sky130A`. Los guiones guardan bancos, condiciones, códigos de salida y ondas junto a sus corridas. `bash scripts/reproduce.sh` genera una nueva corrida Linux de malla completa. `bash scripts/klayout.sh RUTA_DE_CORRIDA independiente` ejecuta la inspección de Windows desde WSL. `bash scripts/verify.sh PRINCIPAL REPRODUCCION` coteja ambos resultados. Respaldo (referencia histórica) · Versiones del PDK y herramientas (referencia histórica) · Manifiesto de entrada (referencia histórica) · [Guion de reproducción](scripts/reproduce.sh)

Validación de cierre (referencia histórica) · [Manifiesto SHA-256 de la entrega](SHA256SUMS.txt)
