# Actividad 10 · Multiplexor 4:1 jerárquico SKY130A

**COMPLETA · Etapa 7 · 2026-11-23 hora local, 2026-11-24 UTC.** El MUX4 seleccionó D0, D1, D2 y D3 para S1S0 = 00, 01, 10 y 11, respectivamente. Pasó 64/64 combinaciones DC y 81/81 muestras transitorias tanto antes como después del layout. Magic obtuvo cero violaciones DRC en las cuatro celdas del diseño. Netgen obtuvo coincidencia única para ambos multiplexores y KLayout verificó sus GDSII. [Matriz de cumplimiento](MATRIZ.md)

## Diseño

El MUX2 calcula `N0 = NAND(D0, NOT(S))`, `N1 = NAND(D1, S)` y `Y = NAND(N0, N1)`. El MUX4 instancia MUX2 tres veces. `x_01` selecciona D0/D1 con S0 y `x_23` selecciona D2/D3 con S0. `x_y` selecciona entre ambas salidas con S1. Todas las etapas comparten VDD y GND. El MUX2 contiene 14 MOS y el MUX4, 42. [MUX2.sch](diseno/MUX2.sch) · [MUX4.sch](diseno/MUX4.sch) · [MUX2.sym](diseno/MUX2.sym) · [MUX4.sym](diseno/MUX4.sym)

| S1S0 | Entrada seleccionada | Casos DC MUX4 pre-layout | Casos DC MUX4 post-layout |
|---|---|---:|---:|
| 00 | D0 | 16/16 | 16/16 |
| 01 | D1 | 16/16 | 16/16 |
| 10 | D2 | 16/16 | 16/16 |
| 11 | D3 | 16/16 | 16/16 |

Los esquemáticos de INV y NAND2 reutilizan las revisiones cerradas de las actividades 1 y 2. El INV usa W/L de 0.42/0.15 µm en ambos MOS. La NAND2 usa 3/0.30 µm en NMOS y 2/0.30 µm en PMOS. Los símbolos provienen de la revisión cerrada de XNOR2, que ya instancia esas interfaces. Se verificaron 40, 49 y 76 huellas de los manifiestos respectivos antes de reutilizarlos. En las copias físicas se conservaron los dispositivos y se añadieron accesos a metal 2. El ruteo de cada MUX usa columnas de metal 2 y pistas de metal 3, con conexión mediante via2. [Originales y revisiones](SHA256_ORIGINALES.txt) · [Construcción física](scripts/fisico.py)

## Verificación eléctrica

Ngspice utilizó la esquina TT de `libs.tech/ngspice/sky130.lib.spice`, VDD = 1.8 V, temperatura de 27 °C, fuentes de entrada ideales de 0/1.8 V y una carga de 10 fF de Y a GND. En cada caso DC se alteraron las fuentes y se resolvió un punto de operación. Los transitorios usaron un orden Gray para las 8 o 64 combinaciones, pulsos de subida y bajada en cada dato seleccionado y una secuencia que conmuta cada selector por separado. Cada estado duró 12 ns. Los flancos PWL fueron de 150 ps, el paso máximo de integración fue de 20 ps y cada muestra se tomó 11 ns después del inicio de su estado. Estímulos MUX2 (referencia histórica) · Estímulos MUX4 (referencia histórica)

Se aceptó un cero entre −0.05 V y 0.36 V y un uno entre 1.44 V y 1.85 V. Los límites de 20 % y 80 % de VDD y la tolerancia de 50 mV fuera de los rieles son criterios de este banco. El retardo se midió entre cruces al 50 % de entrada y salida cuando una sola entrada cambió y la salida debía conmutar. La duración de transición se midió entre 20 % y 80 % en el sentido del flanco. No se prescribió un límite de rendimiento en el PDF. [Código de evaluación](scripts/evaluar.py) · [Medidas](20261124T032409Z_r01/resultados_pre_post.json)

| Celda y condición | DC | Transitorio | Flancos medidos | VOL máx. DC (nV) | VOH mín. DC (V) | Retardo máx. (ps) | Transición máx. (ps) |
|---|---:|---:|---:|---:|---:|---:|---:|
| MUX2 pre | 8/8 | 17/17 | 10/10 | 2.91 | 1.799999986 | 295.76 | 165.00 |
| MUX2 post | 8/8 | 17/17 | 10/10 | 5.33 | 1.799999979 | 539.29 | 354.72 |
| MUX4 pre | 64/64 | 81/81 | 28/28 | 2.91 | 1.799999986 | 664.28 | 166.28 |
| MUX4 post | 64/64 | 81/81 | 28/28 | 6.32 | 1.799999978 | 1640.62 | 509.30 |

El peor retardo de MUX4 fue una subida de Y en el caso transitorio 79. S1S0 pasó de 11 a 10 y cambió de D3 = 0 a D2 = 1. El retardo aumentó 976.34 ps en ese mismo flanco al incluir los parásitos. Las comparaciones por caso, formas de onda y bancos están en la primera corrida. Retardos MUX2 (referencia histórica) · Retardos MUX4 (referencia histórica) · [Gráfica MUX2](20261124T032409Z_r01/MUX2_pre_post_selectores.svg) · [Gráfica MUX4](20261124T032409Z_r01/MUX4_pre_post_selectores.svg)

## Verificación física

| Celda | Layout | DRC `drc(full)` | Dispositivos y RC extraídos | Envolvente GDSII |
|---|---|---:|---|---|
| MUX2 | [MUX2.mag](20261124T032409Z_r01/fisico_rev02/MUX2.mag) | 0 | 14 MOS, 102 R, 97 C | 37.63 × 18.125 µm |
| MUX4 | [MUX4.mag](20261124T032409Z_r01/fisico_rev02/MUX4.mag) | 0 | 42 MOS, 319 R, 310 C | 122.48 × 28.675 µm |
| INV adaptado | INV.mag (referencia histórica) | 0 | 2 MOS | 3.075 × 3.185 µm |
| NAND2 adaptada | NAND2.mag (referencia histórica) | 0 | 4 MOS | 8.00 × 9.825 µm |

Magic usó el estilo `ngspice()`. La extracción para LVS conserva la jerarquía y desactiva el escalado SPICE. La extracción RC aplana temporalmente cada top en memoria, activa capacitancia, acoplamiento y resistencias distribuidas con `extresist`, y fija los umbrales de exportación de R y C en cero. Cada netlist conserva los puertos funcionales y la alimentación. [DRC](20261124T032409Z_r01/fisico_rev02/drc.log) · [Extracción LVS MUX2](20261124T032409Z_r01/fisico_rev02/MUX2_lvs.spice) · [Extracción LVS MUX4](20261124T032409Z_r01/fisico_rev02/MUX4_lvs.spice) · [RC MUX2](20261124T032409Z_r01/MUX2_parasitos.spice) · [RC MUX4](20261124T032409Z_r01/MUX4_parasitos.spice)

Netgen comparó el netlist de Xschem con la extracción LVS y el setup original de SKY130A. La comparación de MUX2 aplanó las celdas base cuyos nombres difieren entre dominios, `INV/inver` y `NAND2/NAND`, y cotejó 7 NMOS, 7 PMOS, 12 redes y 6 puertos. La comparación de MUX4 conservó las tres instancias MUX2 y cotejó sus 11 redes y 9 puertos. El setup permite permutar fuente y drenador, aplica tolerancia de 0.01 a W y L y excluye del LVS propiedades de difusión como AD, AS, PD y PS. Los informes registran coincidencia única, puertos equivalentes y ausencia de discrepancias de propiedades. [LVS MUX2](20261124T032409Z_r01/MUX2_lvs.out) · [LVS MUX4](20261124T032409Z_r01/MUX4_lvs.out)

KLayout 0.30.12 leyó ambos archivos en modo visor, con preferencias desactivadas. Verificó las celdas superiores, las multiplicidades de las instancias, las capas y los marcadores de todos los puertos en M2, `69/16`. El cruce de polisilicio y área activa produjo 14 y 42 canales MOS. Las capturas muestran los accesos M2, las pistas M3 y la repetición de las tres instancias en MUX4. [Inspección MUX2](20261124T032409Z_r01/fisico_rev02/MUX2_klayout_intento02.json) · [Inspección MUX4](20261124T032409Z_r01/fisico_rev02/MUX4_klayout_intento02.json) · [Vista MUX2](20261124T032409Z_r01/fisico_rev02/MUX2_klayout_intento02.png) · [Vista MUX4](20261124T032409Z_r01/fisico_rev02/MUX4_klayout_intento02.png)

| GDSII entregado | SHA-256 inspeccionado |
|---|---|
| [MUX2.gds](20261124T032409Z_r01/fisico_rev02/MUX2.gds) | `d06dd754d6469694e3b41d0e0b3acba88fcf684c1a09cd2585ecfe38062b5705` |
| [MUX4.gds](20261124T032409Z_r01/fisico_rev02/MUX4.gds) | `0d3696f5fdc9a6892648836ec26a8a8aa7079e8606f932348c940378511801e5` |

## Corridas, incidencias y reproducción

- Revisión entregada en `20261124T032409Z_r01`, con layout final en `fisico_rev02`. La referencia Xschem quedó a las 03:26 UTC, el pre-layout a las 03:28, DRC y extracciones a las 03:30, post-layout y LVS a las 03:32 y KLayout a las 03:39. Los logs preservan los comandos de Magic y las salidas completas. Xschem MUX4 (referencia histórica) · Magic (referencia histórica) · Ngspice (referencia histórica) · Netgen (referencia histórica)
- El sondeo de coordenadas de Magic mostró que el nombre acentuado de la celda de prueba se rechazaba y que los valores sin sufijo se interpretaban en lambda. Se repitió con nombres ASCII y coordenadas explícitas en unidades internas, con sufijo `i`. El primer ruteo produjo errores de solape de M2 sobre via1/via2 y de separación en la zona del puerto GND. La revisión 02 alargó el metal en los contactos y desplazó los puertos externos de MUX2. Después se repitió el flujo físico completo sobre esa revisión. Sondeo inicial (referencia histórica) · Sondeo verificado (referencia histórica) · DRC fallido (referencia histórica) · [DRC corregido](20261124T032409Z_r01/fisico_rev02/drc.log)
- El primer lanzamiento de KLayout falló por interoperabilidad WSL dentro del sandbox, con `UtilBindVsockAnyPort:307: socket failed 1`. Se repitió con permiso de interoperabilidad sobre los mismos GDSII y la única salida escrita fue la evidencia en la carpeta nueva. Ambos procesos terminaron con código 0. Intento 1 (referencia histórica) · Inspección válida (referencia histórica)
- La segunda corrida, ejecutada de 03:46:13 a 03:47:33 UTC, reprodujo las métricas, las salidas DC y el LVS. La red RC de MUX4 coincide al normalizar el orden de los capacitores. Su forma de onda post-layout difiere en hasta 1.001 pV en Y. En los GDSII de ambas corridas coincidieron todos los registros de geometría, jerarquía, textos y puertos. Cambiaron las fechas en BGNLIB y BGNSTR, por lo que cada exportación tiene su propio SHA-256. Traza (referencia histórica) · Cotejo (referencia histórica)
- Entorno de la prueba con `PDK_ROOT=/usr/local/share/pdk` y `PDK=sky130A`, open_pdks 1.0.607 (`1fa8856ba7699464219b3c76b5345153ae191149`), Xschem 3.4.8RC, Ngspice 47, Magic 8.3.681, Netgen 1.5.323 y KLayout 0.30.12. El manifiesto identifica los modelos TT y sus inclusiones, las configuraciones de las herramientas y los ejecutables principales. [SHA-256 del entorno](SHA256_ENTORNO.txt)

`bash scripts/reproducir.sh` arranca en un directorio fechado nuevo y repite desde Xschem hasta la exportación. Deja la ruta de su corrida en stdout y todos los comandos en `traza.log`. La inspección se repite con `bash scripts/klayout.sh RUTA_DE_LA_CORRIDA/fisico inspeccion`, usando interoperabilidad WSL. `python3 -B scripts/cotejar.py 20261124T032409Z_r01 RUTA_DE_LA_CORRIDA` compara la reproducción con la entrega. Los respaldos de originales y del estado previo residen bajo `@RESPALDO_HISTORICO@/etapa7_20261124T032409Z_MUX`. [Manifiesto de entrega](SHA256SUMS.txt)
