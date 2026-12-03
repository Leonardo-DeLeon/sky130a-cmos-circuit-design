# Testbenches Xschem definitivos · Etapa 25B

**H-04 y H-05 cerrados.** Ocho bancos editables netlisteados, ejecutados y abiertos en WSLg mediante `circuitos`. Aplican a la página 1, §1 pasos 1 y 2 del PDF y al objetivo funcional de §2. La comparación usa las ondas pre y post históricas de las revisiones definitivas. Los pasos físicos conservan su evidencia acreditada.

## Resultados en nominal

Las fuentes PWL, alimentación y carga del DUT son componentes editables. Se mantuvieron TT, 1.8 V, 27 °C y 10 fF por salida. Se interpoló cada muestra en el RAW. La banda LOW/HIGH de 3–5 es −0.018 a 0.54 V / 1.26 a 1.818 V. En 7–9 se aplicaron LOW ≤ 0.36 V y HIGH ≥ 1.44 V. En 10–11 la banda fue −0.05 a 0.36 V / 1.44 a 1.85 V. NOR2 y AND2 verificaron, además, −5 ns a +4 ns de cada muestra. DEC38 verificó el nanosegundo anterior a cada muestra de origen y destino. Los valores de la tabla son diferencias máximas absolutas de tensión muestreada en el transitorio.

| Act. y DUT | Vectores distintos | Ventanas asentadas | Lecturas de salida | DC adicional | Δ pre histórico (µV) | Δ post histórico (µV) |
|---|---:|---:|---:|---:|---:|---:|
| 3 · [NOR2_COMPACT](Bancos/03_NOR2_COMPACT/TB_NOR2_COMPACT.sch) | 4 | 17/17 | [17/17](Corridas/03_NOR2_COMPACT_20261127T165326389439Z/comprobacion_transitoria.csv) | Histórico | 0.00466059 | 0.261071 |
| 4 · [AND2_COMPACT](Bancos/04_AND2_COMPACT/TB_AND2_COMPACT.sch) | 4 | 17/17 | [17/17](Corridas/04_AND2_COMPACT_20261127T165326455926Z/comprobacion_transitoria.csv) | Histórico | 0.00382738 | 0.00942517 |
| 5 · [OR2](Bancos/05_OR2/TB_OR2.sch) | 4 | 5/5 | [5/5](Corridas/05_OR2_20261127T165326382054Z/comprobacion_transitoria.csv) | Histórico | 1.06137e-07 | 0.000247981 |
| 7 · [XNOR2](Bancos/07_XNOR2/TB_XNOR2.sch) | 4 | 11/11 | [11/11](Corridas/07_XNOR2_20261127T165326386718Z/comprobacion_transitoria.csv) | Histórico | 2.92433e-07 | 0.100775 |
| 8 · [NAND4](Bancos/08_NAND4/TB_NAND4.sch) | 16 | 25/25 | [25/25](Corridas/08_NAND4_20261127T165326388169Z/comprobacion_transitoria.csv) | Histórico | 0.000133613 | 8.57292 |
| 9 · [NOR4](Bancos/09_NOR4/TB_NOR4.sch) | 16 | 25/25 | [25/25](Corridas/09_NOR4_20261127T165326381635Z/comprobacion_transitoria.csv) | Histórico | 0.0099049 | 0.546678 |
| 10 · [MUX4](Bancos/10_MUX4/TB_MUX4.sch) | 64 | 81/81 | [81/81](Corridas/10_MUX4_20261127T165326449255Z/comprobacion_transitoria.csv) | [64/64](Corridas/10_MUX4_20261127T165326449255Z/comprobacion_dc.csv) | 4.7895e-07 | 68.053 |
| 11 · [DEC38](Bancos/11_DEC38/TB_DEC38.sch) | 8 | 176/176 | [1408/1408](Corridas/11_DEC38_20261127T165326457492Z/comprobacion_transitoria.csv) | [64/64](Corridas/11_DEC38_20261127T165326457492Z/comprobacion_dc.csv) | 4.78506e-07 | 0.0932442 |

MUX4 valida Y = D[2·S1 + S0] para sus 64 combinaciones. Las 81 muestras transitorias incluyen la secuencia Gray y los casos dirigidos. DEC38 verifica las ocho palabras de entrada y las ocho salidas activas en alto, con A como bit más significativo y C como menos significativo. Pasaron 88 transiciones en sus dos extremos, 176 ventanas y 1,408 lecturas de salida. DC verificó otras 64 lecturas sobre ocho códigos.

El detector de cruces interpolados de 0.9 V registró un pulso extra de XNOR2 en 00 → 11, de 270.322 ps. DEC38 pre no mostró pulsos extra por ese umbral. Su mayor intervalo sin salida activa fue 286.786 ps, caso 77. El histórico RC de DEC38 registró un pulso en Y1 de 55.380 ps, durante 000 → 011, y su muestra asentada pasó. Se conservaron los CSV de cruces y los SVG. Los criterios de nivel se evaluaron en el punto o la ventana asentados. [Inventario y comparación](INVENTARIO_TESTBENCHES_XSCHEM.csv)

## Identidad de los DUT y de la configuración

Se cotejó por subcircuito cada tarjeta tras unificar mayúsculas, espacios y continuaciones SPICE. Coinciden declaración y orden de puertos, jerarquía, conexiones D/G/S/B, modelos y parámetros, incluidos W/L, nf, multiplicidad y geometría de difusión según la referencia. Se cotejó la declaración global VDD en NOR2 donde está presente. A nivel del banco se verificaron la instancia del top, el enlace del puerto GND a 0, las fuentes, rampas y tiempos de los PWL, VDD, carga, esquina, temperatura y análisis transitorio. El nombre de instancia xDUT y los de los capacitores pertenecen al banco. Los netlists usados por el solver son los que generó Xschem de los esquemas copiados byte a byte. [Manifiestos de origen](Registros/MANIFIESTOS_REVISIONES.csv) · [Dependencias y huellas](Registros/DEPENDENCIAS_DEFINITIVAS.csv)

Para H-04 se buscaron instancias de los tops definitivos en los árboles de Xschem, Magic y las unidades del proyecto. Se localizaron DUT y usos jerárquicos, y para NOR/AND otros bancos de variantes. El banco de NOR2/AND2 conserva los 17 vectores de 25A, el de OR2 los cinco intervalos de la revisión y los de MUX4/DEC38 el PWL íntegro de los decks verificados. La configuración local apunta a los dispositivos estándar de Xschem y modelos SKY130A instalados.

## H-05 · diferencias con los bancos de partida

| Banco de partida | Interfaz, topología y cuerpos | Fuentes, carga y dependencias de la revisión definitiva |
|---|---|---|
| XNOR_2ENTRADAS_TEST | `XNOR_2ENTRADAS.sch` y `XNOR2.sch` son idénticos por SHA-256, al igual que sus dos símbolos. Orden A B VDD GND Y. La red mantiene cuatro NAND más inversor y conserva modelos, dimensiones y cuerpos de las subceldas. El banco cambia al símbolo y jerarquía de la entrega XNOR2. | El original usa PULSE de 1 ns, 160 ns y 5 fF y escribe en una ruta histórica absoluta. Se eligió el ensayo definitivo de 10 fF, PWL de 100 ps y 220 ns. Se incluyeron NAND e inversor de la revisión. |
| NAND_4ENTRADAS_TEST | VDD Z A B C D GND pasa a VDD Y A B C D GND. Los cuatro NMOS en serie cambian de cuerpo en 0 al puerto GND. Los PMOS en paralelo conservan cuerpo en VDD. Los ocho MOS mantienen W/L de 1/0.15 µm, nf=1 y mult=1. | PULSE original de 160 ns, flanco 100 ps y sin carga explícita. El banco definitivo toma las fuentes PWL de la revisión, 500 ns y 10 fF, con los mismos rieles TT y GND en 0. |
| NOR_4ENTRADAS_TEST | VDD A Z GND B C D pasa a VDD A Y GND B C D. Los cuatro NMOS en paralelo cambian de cuerpo en 0 al puerto GND. Los PMOS en serie conservan cuerpo en VDD. Los ocho MOS mantienen W/L de 1/0.15 µm, nf=1 y mult=1. | PULSE original de 160 ns, flanco 100 ps y sin carga explícita. Se adaptó al PWL de 500 ns y 10 fF con los rieles de la definitiva. |

Las diferencias de carga y excitación del antecedente son cambios del banco. El cambio de conexión de cuerpo de NAND4/NOR4 pertenece a sus revisiones ya verificadas. A GND = 0 se iguala la referencia de cuerpo de ambas variantes. El banco nuevo usa 27 °C explícitos. El bloque SPICE fija `.lib`, `.temp`, `.tran` y `.save`. Las fuentes guardan el valor PWL en sus propiedades y muestran una etiqueta corta mediante el símbolo local basado en `vsource.sym`. El controlador externo usa `source` y `run` para adquirir el RAW en una carpeta nueva, y añade `op` por combinación para MUX4 y DEC38.

La adquisición nueva cubre los transitorios nominales indicados y DC exhaustivo de MUX4/DEC38. Los barridos DC de las otras compuertas, el caso XNOR2 de 5 fF, las pruebas de dimensionamiento y resistencia, la capacitancia de NOR4 y el post-layout conservan su evidencia histórica. Los diseños y pruebas físicas originales se verificaron mediante huellas. [Preservación](REGISTRO_PRUEBAS.md) · [Historial de hallazgos](CIERRE_HALLAZGOS.csv)
