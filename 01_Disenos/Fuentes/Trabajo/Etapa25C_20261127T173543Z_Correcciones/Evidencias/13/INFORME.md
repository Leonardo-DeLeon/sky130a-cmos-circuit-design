# Actividad 13 · Sumador completo SKY130A

**COMPLETA · Etapa 10 · 2026-11-23 hora local, 2026-11-24 UTC.** Las dos salidas pasaron las ocho combinaciones DC y las 88 transiciones asentadas en pre y post-layout. Magic obtuvo cero violaciones DRC, Netgen obtuvo coincidencia única en FULL_ADDER y KLayout verificó sus siete puertos. [Matriz de cumplimiento](MATRIZ.md)

## Arquitectura y reutilización

La búsqueda de esquemáticos, layouts y netlists en `.xschem`, `magic_practicas` y `projects` no identificó un Full Adder reutilizable. Se verificaron 168 entradas del manifiesto del Half Adder y 59 de OR2 antes de copiar sus revisiones definitivas. FULL_ADDER reutiliza las dos celdas según su interfaz existente. El netlist de Xschem y la extracción muestran la correspondencia completa. Originales y revisiones (referencia histórica) · [Referencia Xschem](<../../../../Magic/etapa10_20261124T043549Z_FULL_ADDER/20261124T043549Z_r01/FULL_ADDER.spice>) · Extracción LVS (referencia histórica)

| Instancia | Entradas | Salidas | Alimentación |
|---|---|---|---|
| x_ha1 · HALF_ADDER | A, B | S1, C1 | VDD, GND |
| x_ha2 · HALF_ADDER | S1, Cin | S, C2 | VDD, GND |
| x_or · OR2 | C1, C2 | Cout | VDD, GND |

S es la paridad de A, B y Cin. Cout es uno cuando al menos dos entradas son uno. Cada Half Adder conserva su XOR2 CMOS y su AND2 compacta. OR2 conserva el esquema NOR2 más INV y el layout de seis MOS de la Etapa 3. La integración contiene 42 MOS. Esquemático (referencia histórica) · Símbolo (referencia histórica) · Banco Xschem (referencia histórica)

| A | B | Cin | S | Cout |
|---:|---:|---:|---:|---:|
| 0 | 0 | 0 | 0 | 0 |
| 0 | 0 | 1 | 1 | 0 |
| 0 | 1 | 0 | 1 | 0 |
| 0 | 1 | 1 | 0 | 1 |
| 1 | 0 | 0 | 1 | 0 |
| 1 | 0 | 1 | 0 | 1 |
| 1 | 1 | 0 | 0 | 1 |
| 1 | 1 | 1 | 1 | 1 |

## Caracterización eléctrica

Ngspice usó `libs.tech/ngspice/sky130.lib.spice` en TT, VDD de 1.8 V, 27 °C, fuentes ideales de 0/1.8 V y un capacitor de 10 fF de cada salida a GND. Los puntos de operación DC cubren los ocho códigos. El transitorio cubre las 56 transiciones dirigidas alineadas, más las 32 de dos o tres bits con flancos desfasados. El desfase entre entradas que cambian es de 120 ps, en orden A, B, Cin. Los flancos PWL son de 100 ps, cada estado dura 12 ns y el paso máximo es 10 ps. Estímulos (referencia histórica) · Bancos SPICE (referencia histórica)

Los límites asentados son −0.05 a 0.36 V para LOW y 1.44 a 1.85 V para HIGH. Se verificó el nanosegundo previo a cada muestra de origen y de destino, tomadas a −1 ns y +11 ns del primer flanco. También se comprobó el nivel de S1, C1 y C2 en esas ventanas. La evaluación mide retardos entrada-salida al 50 % de VDD y flancos de 20 % a 80 % en las transiciones de una entrada que cambian la salida. Se midieron 24 arcos de S y 12 de Cout. El banco independiente de Xschem pasó las 88 pruebas. Sus 212 486 muestras tuvieron los mismos tiempos y una diferencia máxima de 1.041 µV frente al transitorio pre del banco SPICE. Algoritmo de evaluación (referencia histórica) · Métricas (referencia histórica)

| Medida | S pre → post | Cout pre → post |
|---|---:|---:|
| VOL máximo DC | 10.36 → 20.06 nV | 30.56 → 39.40 nV |
| VOH mínimo DC | 1.799999981 → 1.799999955 V | 1.799999986 → 1.799999983 V |
| tPLH máximo | 649.71 → 2919.89 ps | 595.97 → 2347.32 ps |
| tPHL máximo | 488.80 → 2493.15 ps | 484.02 → 1327.99 ps |
| Asentamiento máximo | 794.38 → 3605.70 ps | 751.09 → 2809.59 ps |

Cin se propaga a Cout con A ≠ B. Se midieron ambos sentidos para AB = 01 y 10. Con AB = 00 y 11, Cout conservó su nivel en las pruebas asentadas de cambio de Cin. DC por caso (referencia histórica) · Retardos por arco (referencia histórica) · [Gráfica Cin → Cout](<../../../../Magic/etapa10_20261124T043549Z_FULL_ADDER/20261124T043549Z_r01/cin_cout.svg>)

| AB | Flanco de Cout | Pre (ps) | Post RC (ps) |
|---|---|---:|---:|
| 01 | Subida | 241.39 | 785.86 |
| 01 | Bajada | 239.23 | 513.70 |
| 10 | Subida | 241.41 | 785.90 |
| 10 | Bajada | 239.23 | 513.18 |

### Glitches y señales internas

La detección usa cruces interpolados de 0.9 V. Se registran pulsos en señales cuyo nivel esperado se mantiene y cruces repetidos en señales que cambian. Los conteos corresponden a las 88 transiciones medidas, con resultados válidos en todos sus orígenes y destinos asentados. Los pulsos son relevantes si las salidas se muestrean durante la conmutación. Pulsos pre (referencia histórica) · Pulsos post (referencia histórica)

| Señal | Pulsos pre / post | Mayor duración pre / post |
|---|---:|---:|
| S | 12 / 18 | 410.57 / 2562.80 ps |
| Cout | 10 / 10 | 325.50 / 2089.64 ps |
| S1 | 4 / 0 | Registrada en el CSV interno |
| C1 | 4 / 0 | Registrada en el CSV interno |
| C2 | 6 / 7 | Registrada en el CSV interno |

El pulso más largo de S en post-layout ocurrió en **111 → 100**, con un mínimo de −18.15 mV. El mayor de Cout ocurrió con un solo cambio de entrada, **111 → 101**. C1 cayó al cruzar 0.9 V a 305.35 ps y C2 subió a 2389.05 ps. Cout bajó durante 2089.64 ps y luego recuperó el nivel HIGH esperado. Este caso muestra la diferencia de tiempo entre las dos ramas de acarreo. Glitch de S (referencia histórica) · Glitch de Cout (referencia histórica)

El caso 65, 010 → 100 con A adelantada, reproduce la condición de intercambio A/B del Half Adder. En pre-layout, S1 cayó durante 108.07 ps, C1 subió durante 132.81 ps y Cout recibió un pulso alto de 63.71 ps. Con RC, en ese mismo caso S1 bajó a 1.511 V y C1 subió a 0.125 V. Cout permaneció por debajo de 0.9 V durante la transición. [Internos pre](<../../../../Magic/etapa10_20261124T043549Z_FULL_ADDER/20261124T043549Z_r01/pre_glitches_internos.csv>) · [Internos post](<../../../../Magic/etapa10_20261124T043549Z_FULL_ADDER/20261124T043549Z_r01/post_glitches_internos.csv>) · [Cruces y extremos de los casos 54 y 65](<analisis_acarreo_interno.json>)

## Diseño y verificación física

Las dos instancias HALF_ADDER comparten una copia idéntica a la revisión verificada, incluidas XOR2_CMOS y AND2_COMPACT. La copia OR2 conserva las capas de transistor, pozos y contactos, con accesos nuevos a metal 3. En el nivel superior, columnas M3 y pistas M4 conectan los siete puertos, los rieles y S1/C1/C2. Los siete puertos externos se exportaron en M3. La envolvente mide 223.01 × 38.28 µm. Layout (referencia histórica) · [Captura KLayout](<../../../../Magic/etapa10_20261124T043549Z_FULL_ADDER/20261124T043549Z_r01/fisico/FULL_ADDER_klayout_intento02.png>)

Magic obtuvo cero violaciones `drc(full)` en FULL_ADDER, HALF_ADDER, OR2, XOR2_CMOS y AND2_COMPACT. La extracción para LVS conserva la jerarquía. La extracción RC aplanó FULL_ADDER en memoria, activó capacitancia, acoplamiento y resistencias distribuidas mediante `extresist`, y usó estilo `ngspice()` con umbrales de exportación cero. El netlist RC contiene 42 MOS, 323 resistencias y 227 entradas capacitivas. Los tres nodos internos conservan sus nombres para el banco. DRC (referencia histórica) · Log RC (referencia histórica) · Netlist RC (referencia histórica)

Netgen comparó FULL_ADDER contra la referencia Xschem con `sky130A_setup.tcl`. Verificó el top integrado con dos HALF_ADDER, una OR2, diez redes y siete puertos, con coincidencia única. Al comparar OR2 aplanó NOR2 e INV del esquemático para cotejarlos con los seis MOS del layout. El setup permite intercambiar fuente y drenador y excluye del cotejo las dimensiones de difusión. Se comprobó por separado que los cuerpos conectan PMOS a VDD y NMOS a GND y que W/L coincide con los bloques verificados. Informe LVS (referencia histórica) · Validación de cierre (referencia histórica)

KLayout 0.30.12 comprobó la celda principal, las cinco definiciones de celda y sus instancias, los siete marcadores de puerto, las capas hasta M4 y los 42 canales. Identificó 16 contactos en pozo N y 16 contactos de sustrato fuera de pozo N. El SHA-256 del GDSII inspeccionado es `2989df10190c5e4734629f69ebaaed3d85ac7e378b29041288b17b343c27efca`. GDSII (referencia histórica) · Inventario KLayout (referencia histórica)

## Trazabilidad y reproducción

- La corrida principal `20261124T043549Z_r01` generó la referencia a las 04:38 UTC. DRC terminó a las 04:40, la extracción y el post-layout a las 04:41, y LVS, exportación e inspección a las 04:42. El primer cotejo entre el banco Xschem y el SPICE usó una tolerancia de 0.1 µV. La diferencia fue de 1.041 µV, con formas de onda de entrada idénticas. Se repitió la evaluación con tolerancia numérica de 10 µV y verificación independiente de las 88 transiciones del banco Xschem. [Códigos de salida](<../../../../../../04_Documentacion/Evidencias/DEC38/reproduccion/codigos.txt>) · Cotejo inicial (referencia histórica) · [Cotejo válido](<../../../../../../04_Documentacion/Evidencias/DEC38/reproduccion/verificacion_pre.log>)
- El primer lanzamiento de KLayout desde el sandbox devolvió `UtilBindVsockAnyPort:307: socket failed 1`. Con la interoperabilidad autorizada se inspeccionó el mismo GDSII en modo visor `-ne` y con preferencias desactivadas `-nc`. Intento inicial (referencia histórica) · Inspección válida (referencia histórica)
- Entorno con PDK_ROOT `/usr/local/share/pdk`, PDK `sky130A`, open_pdks 1.0.607, Xschem 3.4.8RC, Ngspice 47, Magic 8.3.681 y Netgen 1.5.323. Se respaldaron y verificaron 58 archivos locales, 179 archivos PDK y cuatro símbolos Xschem. Originales (referencia histórica) · PDK (referencia histórica) · Símbolos (referencia histórica) · Entorno (referencia histórica)

La segunda corrida confirmó la referencia, el DC, el LVS y los registros geométricos y jerárquicos del GDSII. Cambiaron las fechas del GDSII y el redondeo de cuatro capacitancias, en 0.00001 fF cada una. La máxima variación en retardos o tiempos de flanco fue de 0.000154 ps. Cotejo reproducido (referencia histórica)

`bash scripts/reproducir.sh` repite desde Xschem hasta la exportación en una carpeta fechada nueva. `bash scripts/klayout.sh RUTA_DE_LA_CORRIDA/fisico inspeccion` ejecuta la inspección con interoperabilidad WSL. El respaldo se encuentra en `@RESPALDO_HISTORICO@/etapa10_20261124T043549Z_FULL_ADDER`. [Traza de reproducción](<../../../../../../04_Documentacion/Evidencias/DEC38/reproduccion/traza.log>) · Manifiesto de entrega (referencia histórica)
