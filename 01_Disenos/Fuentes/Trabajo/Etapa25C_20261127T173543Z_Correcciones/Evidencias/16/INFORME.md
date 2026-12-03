# Actividad 16 · Comparador binario de cuatro bits SKY130A

**COMPLETA · Etapa 13 · 2026-11-23 hora local, 2026-11-24 UTC.** Las dos corridas acreditaron 256 combinaciones DC y 80 transiciones asentadas por modelo, DRC sin violaciones, LVS integrado e inspección GDSII.

El [Alcance del PDF docente](<../../../../../../04_Documentacion/REQUISITOS_PDF.md>) pide un comparador de cuatro bits con comparación jerárquica en la página 1, sección 2.II, actividad 16. La sección 1 fija el flujo de ocho pasos. Su metadato de creación es 2026-11-23 09:20:59 UTC−07:00 y su SHA-256 es `bbdde7a0815a6c6e3df0b8aeac725788554c836102cd0115417d5423d5420fa7`.

La búsqueda por nombres y contenido en `.xschem`, `magic_practicas` y `projects` no encontró un comparador de cuatro bits reutilizable. Se seleccionó CMP2 de la Etapa 12, corrida final `20261124T061021Z_r02`. Se comprobaron las 366 entradas de la entrega, 49 entradas de diseño, 197 del entorno y el GDSII de esa corrida. Las copias AND2 compacta y OR2 coinciden con las entregas verificadas de las actividades 4 y 5. Se verificó un respaldo independiente de 374 entradas antes de crear el diseño. [Informe de CMP2](<../../../../Magic/etapa12_20261124T060503Z_CMP2/INFORME.md>) · Respaldo SHA-256 (referencia histórica) · [Huella de la entrega de CMP2](<../../../../Magic/etapa13_20261124T062204Z_CMP4/referencias/SHA256_CMP2.txt>)

## Arquitectura jerárquica

CMP4 compara dos operandos sin signo de cuatro bits. Se exponen A3–A0, B3–B0, GT, EQ, LT, VDD y GND. En Xschem y Magic, el bloque alto recibe A3, A2, B3, B2 y entrega GT_H, EQ_H, LT_H. El bloque bajo recibe A1, A0, B1, B0 y entrega GT_L, EQ_L, LT_L. Con EQ_H bajo, GT_H y LT_H determinan la relación de salida. Con EQ_H alto, las salidas del bloque inferior determinan la relación. Esquemático CMP4 (referencia histórica) · [Símbolo](<../../../../Magic/etapa13_20261124T062204Z_CMP4/diseno/CMP4.sym>) · [Referencia Xschem](<../../../../Magic/etapa13_20261124T062204Z_CMP4/20261124T062634Z_r02/CMP4.spice>)

| Salida | Ecuación | Celdas auxiliares |
|---|---|---|
| GT | `GT_H OR (EQ_H AND GT_L)` | Una AND2 y una OR2 |
| EQ | `EQ_H AND EQ_L` | Una AND2 |
| LT | `LT_H OR (EQ_H AND LT_L)` | Una AND2 y una OR2 |

La arquitectura usa dos CMP2 de 98 MOS, tres AND2 de seis MOS y dos OR2 de seis MOS. El netlist generado conserva las definiciones Xschem de la revisión CMP2. El cotejo por nombre y orden de pines verifica las siete instancias de CMP4 y sus redes, incluidas las tres ramas de EQ_H. El layout conserva las seis definiciones físicas de la referencia. Las cinco compuertas auxiliares se sitúan entre los dos CMP2 y el nuevo ruteo emplea M3 y M4. Generador físico (referencia histórica) · [Control de conexiones y MOS](<../../../../Magic/etapa13_20261124T062204Z_CMP4/referencias/control_fisico.json>)

## Bancos y criterios

Se usaron los modelos SKY130A de `sky130.lib.spice` en TT, fuente ideal de 1.8 V y temperatura de 27 °C. Cada salida GT, EQ y LT tiene 10 fF a GND. Las salidas de los dos CMP2 cargan las puertas receptoras y, en post-layout, los parásitos de la extracción completa. Las formas de onda incluyen las ocho entradas, las tres salidas y los seis nodos entre bloques. En el layout, los seis nodos se observan sobre M4 cerca de la columna conectada al puerto del CMP2 que los genera. Banco Xschem (referencia histórica) · Bancos SPICE reproducibles (referencia histórica)

Se prueban 256 puntos DC. El evaluador obtiene los resultados esperados de la comparación entera de A y B y de sus pares alto y bajo. Se exige un único resultado verdadero en la salida y coincidencia de los seis nodos internos con sus relaciones respectivas. Los estímulos transitorios son PWL de 100 ps, con paso máximo de 10 ps y estados de 32 ns. Los 80 casos se distribuyen en ocho lotes de diez. Hay 48 cambios de un bit en los dos bloques, 24 transiciones multientrada con 120 ps entre flancos al usar desfase, y ocho casos dirigidos de hazard. El lote 00 se comprueba también con el banco Xschem. Estímulos dirigidos (referencia histórica) · Evaluador (referencia histórica)

Los criterios usados para niveles asentados son LOW entre −0.05 y 0.36 V y HIGH entre 1.44 y 1.85 V. Se comprueban ventanas de 1 ns antes del primer flanco y al final del estado, con 100 ps de margen antes del reinicio. El umbral de 0.9 V se usa para detectar cruces, medir retardos y pulsos y contar salidas simultáneas. El asentamiento se mide desde el comienzo del estímulo. Para una salida que cambia con una sola entrada, el retardo se mide desde el cruce de la entrada hasta el último cruce al nivel de destino. Comparación de medidas (referencia histórica)

## Resultados eléctricos

Las **256/256 combinaciones DC** pasaron tanto pre como post-layout RC, con los seis nodos internos correctos. En ambos modelos hubo **120 estados GT, 16 EQ y 120 LT**, siempre con una única salida HIGH. Para las tres salidas, VOL máximo pasó de 30.56 a 54.57 nV y VOH mínimo de 1.7999999862 a 1.7999999602 V. Tabla DC pre (referencia histórica) · Tabla DC post (referencia histórica)

La repetición del banco exacto de CMP2 de la Etapa 12 dio **0.387817 ns pre y 2.906649 ns post** para el caso histórico A `00 → 10`, B `11`. Ambos archivos de forma de onda coincidieron por SHA-256 con los archivados de la Etapa 12. En ese CMP2 aislado se aplicaban 10 fF por salida. Dentro de CMP4, los CMP2 conducen las puertas y el ruteo de la etapa receptora. Referencia reproducida (referencia histórica) · Log de la repetición (referencia histórica)

Las **80/80 transiciones** pasaron en las ventanas asentadas de ambos modelos, incluidas las tres salidas y los seis nodos entre bloques. El banco gráfico Xschem pasó sus diez casos y coincidió con su banco SPICE en 64 116 muestras. La diferencia máxima fue de 0.491 nV. El mayor asentamiento pasó de 1.693 ns en GT a 5.992 ns en EQ. [Resultados pre](<../../../../../../04_Documentacion/Evidencias/DEC38/reproduccion/resultados_pre.json>) · Resultados post (referencia histórica)

| Señal | Mayor retardo de subida, pre → post (ns) | Mayor retardo de bajada, pre → post (ns) | Mayor asentamiento, pre → post (ns) |
|---|---:|---:|---:|
| GT | 0.701 → 5.472 | 0.807 → 3.586 | 1.693 → 5.724 |
| EQ | 0.525 → 5.723 | 0.424 → 3.033 | 1.672 → 5.992 |
| LT | 0.694 → 5.647 | 0.800 → 3.641 | 1.521 → 5.899 |

El peor retardo medido fue la subida de EQ en el caso 27 con una sola entrada que cambia. Los CSV preservan los cruces, amplitudes, estados y diferencias para cada señal. [Gráfica de mayor retardo](<../../../../Magic/etapa13_20261124T062204Z_CMP4/20261124T062634Z_r02/CMP4_retardo.svg>) · Medidas pre/post (referencia histórica)

### Transferencia del glitch de CMP2

Los casos 0–2 aplican `00 → 10` con B del bloque alto en `11`, con las tres relaciones posibles del bloque bajo. Los casos 3 y 4 aplican el mismo cambio en el bloque bajo con EQ_H alto. En los casos 5 y 6, EQ_H está bajo y mantiene la prioridad de la relación superior. El caso 7 intercambia A y B del evento superior para observar GT.

| Caso | Transición de CMP4 | Señal del CMP2 | Ancho interno pre → post (ns) | Ancho en la salida activa pre → post (ns) |
|---|---|---|---:|---:|
| 0 | A `0000 → 1000`, B `1100` | LT_H | 0.344 → 3.242 | LT 0.340 → 3.147 |
| 1 | A `0000 → 1000`, B `1111` | LT_H | 0.342 → 3.235 | LT 0.339 → 3.141 |
| 2 | A `0011 → 1011`, B `1100` | LT_H | 0.342 → 3.235 | LT 0.339 → 3.140 |
| 3 | A `0100 → 0110`, B `0111` | LT_L | 0.342 → 3.015 | LT 0.350 → 3.141 |
| 4 | A `1000 → 1010`, B `1011` | LT_L | 0.342 → 3.015 | LT 0.350 → 3.141 |
| 5 | A `1000 → 1010`, B `0111` | LT_L | 0.342 → 3.009 | GT permanece alta |
| 6 | A `0100 → 0110`, B `1011` | LT_L | 0.342 → 3.009 | LT permanece alta |
| 7 | A `1100`, B `0000 → 1000` | GT_H | 0.321 → 3.264 | GT 0.319 → 3.189 |

En el caso 0, la etapa final reduce el ancho de LT_H un **2.9 %** al umbral de 0.9 V en post-layout. LT_H baja a 72.95 mV y LT baja a −2.90 mV. En el caso 3, la etapa final ensancha el pulso de LT_L un **4.2 %**. LT_L baja a 6.74 mV y LT a −7.74 mV. Ambos pulsos dejan las tres salidas por debajo de 0.9 V durante el mismo intervalo que dura el pulso en LT. Glitch en el bloque alto (referencia histórica) · Glitch en el bloque bajo (referencia histórica)

En los casos enmascarados 5 y 6, la salida válida se mantuvo por encima de 1.794 V post-layout. Las otras salidas subieron como máximo a 15.20 mV. En los ocho casos dirigidos, las salidas que deberían estar bajas quedaron por debajo de 0.9 V, sin activaciones espurias a ese umbral. Las tablas registran cruces y amplitudes aunque las excursiones sean pequeñas. Glitch enmascarado (referencia histórica) · [Transferencia](<hazards_transferencia.csv>) · [Detalle por señal](<hazards_senales.csv>)

| Salidas al menos a 0.9 V | Intervalos pre | Mayor duración pre (ns) | Intervalos post | Mayor duración post (ns) |
|---|---:|---:|---:|---:|
| Cero | 46 | 0.622 | 46 | 3.568 |
| Dos | 23 | 0.592 | 0 | — |
| Tres | 1 | 0.049 | 0 | — |

El máximo sin salida por encima de 0.9 V ocurrió en una transición que cambia la relación. Los pulsos por señal en GT/EQ/LT fueron 8/12/13 pre y 1/4/5 post. Algunas transiciones de varias entradas recorren códigos intermedios. La exclusión mutua exigida se verifica en estados asentados. Los pulsos documentados pueden falsear la lectura durante la conmutación. [Intervalos pre](<../../../../Magic/etapa13_20261124T062204Z_CMP4/20261124T062634Z_r02/CMP4_pre_onehot.csv>) · [Intervalos post](<../../../../Magic/etapa13_20261124T062204Z_CMP4/20261124T062634Z_r02/CMP4_post_onehot.csv>) · Comparación de pulsos (referencia histórica)

## Verificación física

Magic reportó **0 violaciones con `drc(full)`** en las siete definiciones. La envolvente de CMP4 mide 1034.010 × 93.880 µm. Se conservaron las geometrías de la Etapa 12 por contenido. El netlist de LVS conserva la jerarquía. La extracción para simulación RC aplanó una copia en memoria con el estilo `ngspice()`, capacitancia, acoplamiento y resistencias distribuidas, con umbrales cero. El inventario extraído fue de **226 MOS, 1781 resistencias y 1316 entradas capacitivas**. Layout (referencia histórica) · DRC (referencia histórica) · Extracción LVS (referencia histórica) · Extracción RC (referencia histórica) · Log RC (referencia histórica)

El LVS integrado de Netgen con `sky130A_setup.tcl` dio coincidencia única. En CMP4 se comprobaron siete instancias, 21 redes y 13 puertos. El control adicional verificó por nombre y orden las conexiones de las instancias y cotejó las dimensiones W/L, `nf`, `mult` y conexiones de cuerpo de 113 PMOS y 113 NMOS en la referencia Xschem y las dos extracciones. LVS integrado (referencia histórica) · [Inventario y redes RC](<../../../../Magic/etapa13_20261124T062204Z_CMP4/referencias/control_fisico.json>)

KLayout 0.30.12 confirmó la celda superior CMP4, sus 13 puertos en M3, la jerarquía de siete celdas y los 226 canales MOS. El cotejo de cada una de las seis definiciones reutilizadas frente al GDSII de CMP2 verificó geometría, capas, etiquetas e instancias. Inventario principal (referencia histórica) · [Captura](<../../../../Magic/etapa13_20261124T062204Z_CMP4/20261124T062634Z_r02/fisico/CMP4_klayout_aprobado.png>)

### Trazabilidad de las dos exportaciones GDSII

El GDSII definitivo corresponde a la corrida principal `20261124T062634Z_r02`. **KLayout inspeccionó ambos archivos** en ejecuciones autorizadas separadas. En cada caso, el argumento `gds_path` del comando guardado, la huella del inventario y el mensaje `KLAYOUT_PASS` identifican el archivo correspondiente.

| Corrida | SHA-256 del archivo inspeccionado | Evidencia archivada |
|---|---|---|
| Principal · GDSII definitivo | `b334352f1cee6cdfd15bf57195dcbfeb1e1c9788648ab5d3750babcf118edc71` | GDSII (referencia histórica) · Registro KLayout (referencia histórica) · Inventario (referencia histórica) · [Manifiesto GDSII](<../../../../../../04_Documentacion/Evidencias/DEC38/reproduccion/fisico/SHA256_GDS.txt>) |
| Reproducción independiente | `b96e684907a9ae07cec0e768b33ec930041c0324c0cf6f16311921bc6603e53d` | GDSII (referencia histórica) · Registro KLayout (referencia histórica) · Inventario (referencia histórica) · [Manifiesto GDSII](<../../../../../../04_Documentacion/Evidencias/DEC38/reproduccion/fisico/SHA256_GDS.txt>) |

En la revisión documental del 24 de noviembre de 2026 UTC se compararon los dos archivos de 98 162 bytes registro por registro. **Solo difieren ocho bytes**, uno en `BGNLIB` y uno en cada uno de los siete `BGNSTR`. En esos ocho registros cambió el campo de segundos de la segunda marca de fecha, de `06` a `08`. Al poner a cero en memoria las cargas de fecha de esos registros, los dos archivos quedan idénticos byte por byte. Los 7898 registros conservan orden, tipo y longitud, y el SHA-256 de la comparación normalizada es `497391afd1c2ff1c6a8c23f2ec98eb7b9657e53b760df8403ecb0f94e29cfb66`.

Los inventarios archivados coinciden en la geometría, las siete celdas, las instancias y sus transformaciones, los 13 puertos en M3 y los 226 canales MOS. Los netlists de LVS son idénticos por SHA-256 y el control físico coincide en los 113 PMOS, 113 NMOS y sus propiedades verificadas. El cotejo se realizó sobre los archivos y registros existentes. LVS principal (referencia histórica) · LVS de reproducción (referencia histórica) · [Control físico principal](<../../../../Magic/etapa13_20261124T062204Z_CMP4/referencias/control_fisico.json>) · [Control físico de reproducción](<../../../../Magic/etapa13_20261124T062204Z_CMP4/referencias/control_fisico.json>)

## Reproducción y cierre

La corrida independiente `20261124T062634Z_reproduccion` repitió desde Xschem hasta KLayout. Coincidieron la referencia, los puntos DC, el transitorio pre-layout y el LVS. Cinco valores de capacitancia cambiaron por redondeo, hasta 0.00001 fF. La mayor diferencia entre formas de onda post-layout fue de 1.818 nV y la mayor diferencia de tiempos medidos fue de 2.59 × 10⁻⁷ ps. Cotejo (referencia histórica) · Traza principal (referencia histórica) · Traza independiente (referencia histórica)

Entorno de cierre con open_pdks 1.0.607, Xschem 3.4.8RC, Ngspice 47, Magic 8.3.681, Netgen 1.5.323 y KLayout 0.30.12. En las corridas se usaron `PDK_ROOT=/usr/local/share/pdk` y `PDK=sky130A`. Ngspice se limitó a un hilo OpenMP por análisis. `bash scripts/reproducir.sh` genera una carpeta fechada y repite el flujo hasta exportación. `bash scripts/klayout.sh RUTA_DE_CORRIDA aprobado` inspecciona el GDSII con la interoperabilidad WSL. Las trazas conservan las fechas UTC, comandos, carpetas y códigos de salida. Manifiesto del entorno (referencia histórica) · [Códigos de salida](<../../../../../../04_Documentacion/Evidencias/DEC38/reproduccion/codigos.txt>) · Incidencias (referencia histórica)

La actividad 16 queda **COMPLETA**. [Matriz](MATRIZ.md) · Validación de cierre (referencia histórica) · Manifiesto de entrega (referencia histórica)
