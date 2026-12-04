# Actividad 12 · Medio sumador SKY130A

**COMPLETA · Etapa 9 · 2026-11-23 hora local, 2026-11-24 UTC.** El medio sumador pasó las cuatro combinaciones DC para S y C y las 20 transiciones asentadas, antes y después de incluir parásitos RC. Magic obtuvo cero violaciones DRC, Netgen confirmó la equivalencia del circuito integrado y KLayout verificó los seis puertos. [Matriz de cumplimiento](MATRIZ.md)

## Elección de XOR2 y arquitectura

La búsqueda de esquemáticos, layouts y netlists en `.xschem`, `magic_practicas` y `projects` no encontró un medio sumador reutilizable. Las dos XOR2 cerradas ofrecen entradas A/B, salida Y y alimentación VDD/GND. Las dos geometrías históricas exponen los puertos en M2. Los retardos históricos se midieron a 0.9 V con flancos de 100 ps, 10 fF, TT, 1.8 V y 27 °C. [Comparación de la actividad 6](<../XOR_SKY130/etapa1_20261123T221824Z_XOR2_CMOS/INFORME_XOR2.md>)

| Variante histórica | MOS y dimensiones W/L en µm | Envolvente GDSII | tPLH/tPHL máx. pre | tPLH/tPHL máx. post |
|---|---|---|---:|---:|
| XOR2 CMOS | 12. PMOS 2/0.30 y 4/0.30. NMOS 1/0.30 y 2/0.30. | 92.875 × 16.25 µm, 1509.21875 µm² | 269.533 / 226.959 ps | 521.283 / 417.380 ps |
| XOR2 NAND | 16 en cuatro NAND2. PMOS 2/0.30 y NMOS 3/0.30. | 124.875 × 16.50 µm, 2060.4375 µm² | 501.288 / 368.804 ps | 877.745 / 622.408 ps |

Se eligió XOR2 CMOS por su área envolvente **26.8 % menor**, cuatro dispositivos menos y menores retardos históricos. Su esquemático contiene los MOS directamente. La XOR con NAND incorpora además el esquema y símbolo de NAND como dependencias eléctricas. La AND2 compacta es la revisión cerrada de 2026-10-19 con su acceso M2 verificado en la Etapa 8. Sus seis MOS conservan W/L de 0.42/0.15 µm. Ambas celdas usan modelos SKY130A de 1.8 V, un dedo por MOS y cuerpos PMOS a VDD y NMOS a GND. [Dependencias verificadas](SHA256_ORIGINALES.txt)

HALF_ADDER contiene dos instancias en paralelo. A y B alimentan ambas, la salida Y de XOR2 se exporta como S y Z de AND2 se exporta como C. VDD y GND son comunes. El testbench es una hoja Xschem independiente con el DUT, las dos cargas, la fuente de alimentación y el plan transitorio completo. Se ejecutó su netlist y se cotejó con el transitorio pre del banco SPICE. Las 64 266 muestras tuvieron instantes e inputs idénticos y diferencias máximas de 0.61 nV en S y 1.19 nV en C. [Esquemático](diseno/HALF_ADDER.sch) · [Símbolo](diseno/HALF_ADDER.sym) · [Banco Xschem](diseno/TB_HALF_ADDER.sch) · [Referencia](20261124T041950Z_r01/HALF_ADDER.spice)

## Caracterización eléctrica

Ngspice usó `libs.tech/ngspice/sky130.lib.spice` en TT, 1.8 V y 27 °C. Se colocó una carga de 10 fF en cada salida. El DC fija fuentes ideales de 0/1.8 V y resuelve un punto de operación para cada código. El transitorio cubre los doce pares dirigidos de códigos distintos con flancos alineados, además de las cuatro transiciones de dos bits con A adelantada y las cuatro con B adelantada. Los flancos PWL duran 100 ps y el adelanto es de 120 ps. Cada estado dura 8 ns y el paso máximo de integración es 5 ps. Plan de estímulos (referencia histórica) · [Banco SPICE](scripts/banco.py)

| A | B | S | C |
|---:|---:|---:|---:|
| 0 | 0 | 0 | 0 |
| 0 | 1 | 1 | 0 |
| 1 | 0 | 1 | 0 |
| 1 | 1 | 0 | 1 |

Los niveles asentados se aceptan de −0.05 a 0.36 V para LOW y de 1.44 a 1.85 V para HIGH. En transitorio se comprueba el nanosegundo anterior a las muestras de origen y destino, 1 ns antes y 7 ns después del inicio de la conmutación. Se midieron ocho retardos de S y cuatro de C en transiciones de una sola entrada, entre los cruces del 50 % de la entrada y la salida. La duración de flanco se mide entre 20 % y 80 %. Los tiempos de asentamiento se refieren al inicio del primer flanco y a la última entrada de la salida en su nivel final de 20/80 %. [Evaluación](scripts/evaluar.py) · [DC por salida](20261124T041950Z_r01/comparacion_dc.csv) · [Retardos y transiciones por arco](20261124T041950Z_r01/comparacion_retardos.csv)

| Medida | S pre → post | C pre → post |
|---|---:|---:|
| VOL máx. DC | 10.36 → 19.02 nV | 30.56 → 39.75 nV |
| VOH mín. DC | 1.799999981 → 1.799999956 V | 1.799999986 → 1.799999975 V |
| tPLH máx. | 269.67 → 984.61 ps | 184.46 → 511.58 ps |
| tPHL máx. | 226.62 → 498.53 ps | 137.18 → 246.46 ps |
| Asentamiento máx. | 416.57 → 1493.11 ps | 459.02 → 959.31 ps |

El detector de glitches interpola los cruces repetidos de 0.9 V. En el pre-layout, S cruzó ese umbral dos veces de ida y vuelta en transiciones donde sus niveles finales coincidían. Con A adelantada, 01 → 10 produjo un pulso bajo de **121.39 ps** con mínimo de **0.694 V** y 11 → 00 produjo un pulso alto de **72.07 ps** con pico de **1.000 V**. El desfase de entradas introduce un código intermedio en ambos casos. En el post-layout ninguna excursión de nivel constante cruzó 0.9 V. En 01 → 10, S bajó hasta **1.297 V**, por debajo del umbral HIGH asentado de 1.44 V. El mayor pico post de C entre estados con C baja fue **0.277 V**. [Glitches pre](20261124T041950Z_r01/pre_glitches.csv) · [Glitches post](20261124T041950Z_r01/post_glitches.csv) · [Pulsos y extremos post](20261124T041950Z_r01/post_tran.csv) · [Gráfica 01 → 10](20261124T041950Z_r01/glitch_max.svg) · [Gráfica 00 → 11 alineada](20261124T041950Z_r01/transicion_00_11.svg)

## Diseño y verificación física

Se añadieron accesos por via2 a los buses M2 de las copias de XOR2 y AND2, con un tramo M2 para separar el acceso de B en AND2. El nivel superior conecta columnas M3 y pistas M4 mediante via3. Los seis marcadores externos están en M3 y la envolvente GDSII mide 107.61 × 24.53 µm. Las copias conservan las capas de transistor, pozo y contactos de los originales. KLayout contó 7 contactos en pozo N y 7 contactos de sustrato fuera de pozo N. [Layout integrado](20261124T041950Z_r01/fisico/HALF_ADDER.mag) · [Vista](20261124T041950Z_r01/fisico/HALF_ADDER_klayout_intento03.png) · [Inventario](20261124T041950Z_r01/fisico/HALF_ADDER_klayout_intento03.json)

Magic comprobó HALF_ADDER, XOR2_CMOS y AND2_COMPACT con `drc(full)`, con cero violaciones en las tres celdas. La extracción para LVS preservó las dos instancias y sus interfaces. La extracción RC aplanó temporalmente el diseño y activó capacitancias, acoplamiento y resistencias distribuidas mediante `extresist`. Usó el estilo `ngspice()` y umbrales cero. El netlist post-layout contiene 18 MOS, 129 resistencias y 94 entradas capacitivas. [DRC](20261124T041950Z_r01/fisico/drc.log) · [Extracción LVS](20261124T041950Z_r01/fisico/HALF_ADDER_lvs.spice) · [Extracción RC](20261124T041950Z_r01/HALF_ADDER_parasitos.spice)

Netgen comparó la celda superior HALF_ADDER extraída con la referencia de Xschem usando `sky130A_setup.tcl`. Confirmó las seis redes superiores y las dos instancias. Los informes de las subceldas muestran 12 MOS en XOR2 y seis en AND2. Se comprobaron las cuatro terminales, incluidos los cuerpos, y las propiedades W/L. El setup permite intercambiar fuente y drenador y excluye del cotejo las áreas y perímetros de difusión. La comparación terminó con coincidencia única y equivalencia de puertos. [Informe de Netgen](20261124T041950Z_r01/HALF_ADDER_lvs.out) · Control de cierre (referencia histórica)

El SHA-256 del GDSII inspeccionado es `1aea7bc3d723c211a573a55b5b47e99fea3d7c166e860a4af75d58a928e65ee8`. KLayout 0.30.12 comprobó HALF_ADDER, XOR2_CMOS y AND2_COMPACT, así como los seis puertos, 18 canales MOS y las capas hasta M4. [GDSII](20261124T041950Z_r01/fisico/HALF_ADDER.gds) · SHA-256 (referencia histórica)

## Trazabilidad

- La corrida principal `20261124T041950Z_r01` generó el netlist a las 04:22 UTC, completó el pre-layout a las 04:23, DRC y extracción a las 04:25, LVS y GDSII a las 04:26 e inspección a las 04:27. Códigos de salida (referencia histórica) · [Métricas pre/post](20261124T041950Z_r01/resultados_pre_post.json)
- La interoperabilidad WSL del primer intento de KLayout falló por `UtilBindVsockAnyPort:307: socket failed 1`. Con interoperabilidad autorizada, el verificador inicial buscó todos los puertos de AND2 en M2. Magic asoció A, Z, VDD y GND a los nuevos via2 y los exportó en M3. El acceso B conserva su etiqueta en M2. Se corrigió el verificador para comprobar ambos niveles y se repitió la inspección sobre el mismo SHA-256. Intento WSL (referencia histórica) · Diagnóstico de puertos (referencia histórica) · Inspección válida (referencia histórica)
- Se verificaron los manifiestos históricos de XOR2 CMOS, XOR2 NAND, AND2 y DEC38 de 65, 65, 94 y 151 entradas. El respaldo fechado contiene 55 entradas locales, 179 archivos del PDK y cuatro símbolos del banco. El flujo usó PDK_ROOT `/usr/local/share/pdk`, PDK `sky130A`, open_pdks 1.0.607, Xschem 3.4.8RC, Ngspice 47, Magic 8.3.681 y Netgen 1.5.323. [Originales](SHA256_ORIGINALES.txt) · [Entorno](SHA256_ENTORNO.txt) · PDK (referencia histórica) · Símbolos del banco (referencia histórica)

La corrida independiente reprodujo las métricas y el LVS. La mayor diferencia en las medidas por arco fue de 7.86 × 10⁻¹⁰ ps por redondeo numérico. El GDSII coincidió en geometría, jerarquía y puertos. Las fechas de exportación explican su SHA-256 distinto. Cotejo de reproducción (referencia histórica)

`bash scripts/reproducir.sh` ejecuta el flujo hasta exportación GDSII en una carpeta fechada nueva. Desde esa corrida, `bash scripts/klayout.sh RUTA_DE_LA_CORRIDA/fisico inspeccion` repite la inspección con interoperabilidad WSL. El respaldo reside bajo `@RESPALDO_HISTORICO@/etapa9_20261124T041950Z_HALF_ADDER`. Traza de reproducción (referencia histórica) · [Manifiesto de entrega](SHA256SUMS.txt)
