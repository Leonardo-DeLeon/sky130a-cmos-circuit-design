# Actividad 15 · Comparador binario de dos bits SKY130A

**COMPLETA · Etapa 12 · 2026-11-23 hora local, 2026-11-24 UTC.** Las corridas principal e independiente acreditaron los 16 estados DC y las 112 transiciones asentadas por modelo, cero violaciones DRC, coincidencia LVS e inspección GDSII.

El [Alcance del PDF docente](<../../../../../../04_Documentacion/REQUISITOS_PDF.md>) identifica la comparación binaria de dos bits en la página 1, sección 2.II, actividad 15. La sección 1 exige el flujo de ocho pasos. El PDF tiene metadato de creación 2026-11-23 09:20:59 UTC−07:00 y SHA-256 `bbdde7a0815a6c6e3df0b8aeac725788554c836102cd0115417d5423d5420fa7`.

La inspección por nombres y contenido en `.xschem`, `magic_practicas` y `projects` no identificó un comparador binario reutilizable. Se comprobaron los manifiestos de XNOR2 (76 entradas), AND2 compacta de 2026-10-19 (94), OR2 (59) e INV (40) antes de crear la nueva carpeta. El inversor directo reutiliza el esquema corregido y la geometría de la Etapa 2. El respaldo independiente conserva 306 entradas, incluidas las entregas verificadas de las cuatro compuertas, sus evidencias, las entradas de esta etapa y el estado del proyecto previo. Respaldo SHA-256 (referencia histórica) · Entradas de la entrega (referencia histórica)

## Arquitectura

CMP2 compara dos enteros sin signo de dos bits. Sus nueve puertos son A1, A0, B1, B0, GT, EQ, LT, VDD y GND. Cada instancia CMP1 entrega `Gi = Ai · ¬Bi`, `Ei = XNOR(Ai,Bi)` y `Li = ¬Ai · Bi`. La composición de los dos bits usa las ecuaciones siguientes.

| Salida | Ecuación | Realización de CMP2 |
|---|---|---|
| GT | `G1 + E1 · G0` | `G1` habilita la salida directamente. La rama de `G0` pasa por AND2 con `E1`. |
| EQ | `E1 · E0` | AND2 de ambos resultados XNOR. |
| LT | `L1 + E1 · L0` | `L1` habilita la salida directamente. La rama de `L0` pasa por AND2 con `E1`. |

El operador `+` representa OR. Si el bit superior difiere, E1 vale cero y la relación depende de G1 o L1. Si coincide, decide el bit inferior. La misma regla de composición permite combinar un CMP2 para el par alto y otro para el par bajo del futuro comparador de cuatro bits. Cada CMP1 tiene una XNOR2, dos AND2 y dos INV. CMP2 instancia dos CMP1, tres AND2 y dos OR2, con 98 MOS en total. CMP1.sch (referencia histórica) · CMP1.sym (referencia histórica) · CMP2.sch (referencia histórica) · CMP2.sym (referencia histórica)

En la copia Xschem de XNOR2 se reubicó el símbolo de su inversor para usar el mismo símbolo de inversor que emplea OR2. Las cinco instancias y sus redes conservan la conectividad de la referencia verificada. Las cuatro geometrías nativas se copiaron directamente. CMP1 y CMP2 contienen los nuevos accesos a los pines de las subceldas y sus pistas M3/M4. Referencia Xschem generada (referencia histórica) · Generador de layout (referencia histórica)

## Condiciones y criterios

Los bancos usan modelos `sky130.lib.spice` en TT, fuente ideal de 1.8 V y 27 °C. Cada salida externa GT, EQ y LT tiene 10 fF a GND. E1 y E0 se observan con la carga de sus puertas receptoras y la extracción física en post-layout. Se barre DC con 16 puntos de operación y el resultado esperado se calcula de forma independiente mediante las comparaciones enteras A > B, A = B y A < B. Se exigen las tres salidas correctas y exactamente una HIGH, además del nivel correcto de E1 y E0. Bancos y estímulos (referencia histórica) · Evaluador independiente (referencia histórica)

Se aplicaron flancos PWL de 100 ps, paso máximo de 10 ps y estados de 20 ns. El conjunto contiene las 64 transiciones dirigidas de una sola entrada y 48 multientrada, con 16 alineadas y 32 desfasadas en dos órdenes. Entre los flancos de una transición desfasada hay 120 ps. Los 112 vectores se distribuyen en cuatro lotes de 28. El banco gráfico Xschem prueba el lote 03. Banco Xschem (referencia histórica) · Estímulos (referencia histórica)

Los niveles asentados son LOW entre −0.05 y 0.36 V y HIGH entre 1.44 y 1.85 V. Se verifican en ventanas de 1 ns antes del primer flanco y antes del final del estado, dejando 100 ps respecto al reinicio. Los retardos de una sola entrada se miden desde el cruce de 0.9 V de esa entrada hasta el último cruce al nivel lógico de destino. Los tiempos de asentamiento se cuentan desde el primer flanco PWL. La evaluación transitoria registra cruces de 0.9 V, ancho y amplitud de cada pulso e intervalos con cero, dos o tres salidas altas a ese umbral. Comparación de tiempos (referencia histórica)

## Verificación eléctrica

Las **16/16 combinaciones DC** y las **112/112 transiciones en sus ventanas asentadas** cumplieron en pre y post-layout. En DC las salidas seleccionan GT en seis casos, EQ en cuatro y LT en seis. VOL máximo en las tres salidas fue de 30.56 → 45.21 nV y VOH mínimo de 1.7999999862 → 1.7999999695 V. El banco Xschem pasó sus 28 casos. Sus 112 530 muestras tuvieron tiempos coincidentes con el banco SPICE y una diferencia máxima de 0.197 µV para todas las señales medidas. Tabla DC pre (referencia histórica) · Tabla DC post (referencia histórica) · [Resultados pre](<../../../../../../04_Documentacion/Evidencias/DEC38/reproduccion/resultados_pre.json>) · Resultados post (referencia histórica)

| Salida | Retardo máximo de subida, pre → post (ns) | Retardo máximo de bajada, pre → post (ns) | Asentamiento máximo, pre → post (ns) |
|---|---:|---:|---:|
| GT | 0.641 → 4.279 | 0.698 → 2.795 | 1.115 → 5.251 |
| EQ | 0.585 → 4.045 | 0.595 → 2.577 | 1.096 → 5.058 |
| LT | 0.633 → 4.469 | 0.691 → 2.840 | 1.150 → 5.585 |

El mayor retardo post-layout fue **4.469 ns** en la subida de LT cuando A se mantiene en `10` y B cambia de `01` a `11`. Durante esa transición, GT baja antes de que LT suba y las tres salidas quedan por debajo de 0.9 V durante **3.013 ns**. [Gráfica del peor retardo](<../../../../Magic/etapa12_20261124T060503Z_CMP2/20261124T061021Z_r02/CMP2_retardo.svg>)

En el caso 15, A cambia de `00` a `10` con B fijo en `11`. Solo sube A1 y la relación es A < B en ambos estados. La rama L1 se desactiva antes de que la rama E1 · L0 sostenga LT. LT cae y las tres salidas quedan por debajo de 0.9 V durante **0.388 ns pre y 2.907 ns post-layout**. En post-layout los cruces ocurren a 1.585 y 4.491 ns y LT alcanza un mínimo de 1.890 mV. Gráfica del glitch (referencia histórica) · [Pulsos pre/post](<CMP2_comparacion_pulsos.csv>)

| Salidas por encima de 0.9 V | Intervalos pre | Mayor intervalo pre (ns) | Intervalos post | Mayor intervalo post (ns) |
|---|---:|---:|---:|---:|
| Ninguna | 57 | 0.421 | 68 | 3.013 |
| Dos | 41 | 0.416 | 0 | — |
| Tres | 1 | 0.111 | 0 | — |

Los intervalos incluyen cambios de relación y pulsos espurios cuando la relación final coincide con la inicial. En transiciones multientrada pueden existir códigos intermedios. Los pulsos por señal registrados en GT/EQ/LT fueron 10/14/10 pre y 2/0/2 post. La exclusión mutua se verificó en los estados asentados. Los glitches pueden falsear la lectura durante la conmutación. El PDF exige comparación binaria y el flujo de verificación. El criterio de una única salida alta aplica a los estados asentados de la Etapa 12. [Intervalos pre](<../../../../Magic/etapa12_20261124T060503Z_CMP2/20261124T061021Z_r02/CMP2_pre_onehot.csv>) · [Intervalos post](<../../../../Magic/etapa12_20261124T060503Z_CMP2/20261124T061021Z_r02/CMP2_post_onehot.csv>) · Comparación por caso (referencia histórica)

## Verificación física

Magic obtuvo **0 violaciones** con `drc(full)` en las seis definiciones y una envolvente de 481.510 × 60.180 µm en CMP2. Las cuatro hojas coinciden por contenido con las geometrías fuente. La referencia, la extracción jerárquica para LVS y la extracción para simulación se conservan por separado. Para la extracción RC se aplanó una copia en memoria, con estilo `ngspice()`, capacitancia, acoplamiento y resistencia distribuida, y umbrales cero. El netlist contiene **98 MOS, 770 resistencias y 573 entradas capacitivas**. Layout (referencia histórica) · DRC (referencia histórica) · Extracción LVS (referencia histórica) · Extracción RC (referencia histórica) · Log RC (referencia histórica)

Netgen obtuvo coincidencia única con `sky130A_setup.tcl` en el comparador integrado, con 17 redes y nueve puertos. El control adicional verifica las conexiones de CMP1 y CMP2 por nombre de puerto y coteja el inventario de los 49 PMOS y 49 NMOS, sus W/L, `nf`, `mult` y cuerpos a los rieles correspondientes. Las definiciones de INV que aparecen como dispositivos en el resumen LVS de CMP1 se aplanaron para el cotejo, y la jerarquía física se comprobó sobre la exportación. Informe Netgen (referencia histórica) · [Control físico](<../../../../Magic/etapa13_20261124T062204Z_CMP4/referencias/control_fisico.json>)

KLayout 0.30.12 confirmó la celda superior CMP2, dos instancias CMP1 y la jerarquía de seis definiciones, los nueve puertos en M3 y 98 canales MOS. El SHA-256 del GDSII principal es `60f3e68f8da5cd092e65d7f4fd5c6bf952fc2cc5562e93294bbfcc4c2d42b217`. GDSII (referencia histórica) · Inventario de KLayout (referencia histórica) · [Captura](<../../../../Magic/etapa12_20261124T060503Z_CMP2/20261124T061021Z_r02/fisico/CMP2_klayout_aprobado.png>)

## Reproducción y cierre

La corrida independiente `20261124T061158Z_reproduccion` repitió desde la generación del netlist hasta la inspección GDSII. La referencia Xschem, los estímulos, los puntos DC pre y post, el transitorio pre y el LVS coincidieron. El GDSII coincide en sus 6450 registros al excluir los campos de fecha y el inventario de KLayout es idéntico. Una capacitancia de extracción varió por redondeo en 0.00001 fF. El mayor cambio entre formas de onda post-layout fue **0.1574 µV** y el mayor cambio en medidas de tiempo fue **0.000248 ps**. Cotejo independiente (referencia histórica) · Traza principal (referencia histórica) · Traza independiente (referencia histórica)

Herramientas de las corridas finales con open_pdks 1.0.607, Xschem 3.4.8RC, Ngspice 47, Magic 8.3.681, Netgen 1.5.323 y KLayout 0.30.12. Ambas usaron `PDK_ROOT=/usr/local/share/pdk` y `PDK=sky130A`. Los bancos se ejecutaron con un hilo OpenMP por proceso. Las trazas registran fechas UTC, comandos, carpetas y códigos de salida. `bash scripts/reproducir.sh` crea una carpeta fechada y repite hasta la exportación. `bash scripts/klayout.sh RUTA_DE_CORRIDA aprobado` inspecciona el GDSII con interoperabilidad WSL. Entorno por SHA-256 (referencia histórica) · [Códigos de salida](<../../../../../../04_Documentacion/Evidencias/DEC38/reproduccion/codigos.txt>) · Incidencias (referencia histórica)

La actividad 15 queda **COMPLETA**. [Matriz de cumplimiento](MATRIZ.md) · Validación de cierre (referencia histórica) · Manifiesto de entrega (referencia histórica)
