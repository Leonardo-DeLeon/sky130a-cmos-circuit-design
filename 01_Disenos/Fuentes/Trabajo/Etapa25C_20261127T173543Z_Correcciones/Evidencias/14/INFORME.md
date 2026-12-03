# Actividad 14 · Sumador de cuatro bits SKY130A

**COMPLETA · Etapa 11 · 2026-11-23 hora local, 2026-11-24 UTC.** Las corridas principal e independiente acreditaron los 512 casos DC, las 100 transiciones asentadas por modelo, DRC, LVS e inspección GDSII del RCA4.

## Requisitos y revisión

El [Alcance del PDF docente](<../../../../../../04_Documentacion/REQUISITOS_PDF.md>) especifica un sumador de cuatro bits con arquitectura Ripple Carry Adder en la página 1, sección 2.II. La sección 1 fija el flujo digital de Xschem a KLayout. El metadato de creación del PDF es 2026-11-23 09:20:59 UTC−07:00. SHA-256 `bbdde7a0815a6c6e3df0b8aeac725788554c836102cd0115417d5423d5420fa7`. Los 512 casos, las condiciones nominales y el análisis dirigido se aplican según el alcance de la Etapa 11.

La jerarquía reutiliza el Full Adder de la Etapa 10, revisión `20261124T043549Z_r01`. Se comprobó el manifiesto de 204 entradas de esa entrega, las 168 de Half Adder y las 59 de OR2. Se verificaron también las 197 entradas del manifiesto del entorno. El respaldo de Etapa 11 (referencia histórica) conserva 212 entradas con rutas relativas a `@PERFIL_HISTORICO@`, incluida la entrega completa de Etapa 10 y el estado del proyecto anterior a esta etapa. Las copias de sus esquemáticos, símbolos, configuración Xschem y geometría Magic se cotejaron por contenido. [Fuente del Full Adder](<../../../../Magic/etapa10_20261124T043549Z_FULL_ADDER/INFORME.md>) · Entradas reproducibles (referencia histórica)

| Instancia | Entradas | Salidas |
|---|---|---|
| FA0 | A0, B0, Cin | S0, C1 |
| FA1 | A1, B1, C1 | S1, C2 |
| FA2 | A2, B2, C2 | S2, C3 |
| FA3 | A3, B3, C3 | S3, Cout |

El esquemático y el layout exponen A0–A3, B0–B3, Cin, S0–S3, Cout, VDD y GND. Cada Full Adder integra dos Half Adder y una OR2, con 42 MOS. En Magic las cuatro instancias son traslaciones de una misma definición. Los acarreos se enrutan en M4 y se etiquetan junto al puerto de la etapa receptora. M3 da acceso a los 16 puertos y M4 distribuye las dos alimentaciones. Esquemático (referencia histórica) · [Símbolo](<../../../../Magic/etapa11_20261124T052902Z_RCA4/diseno/RCA4.sym>) · Banco Xschem (referencia histórica) · Trazado (referencia histórica)

## Condiciones y método eléctrico

Los bancos usan los modelos `sky130A/libs.tech/ngspice/sky130.lib.spice` en TT a 27 °C. La fuente VDD es ideal de 1.8 V. Los niveles de estímulo son 0 y 1.8 V. Cada una de S0–S3 y Cout tiene 10 fF a GND. C1, C2 y C3 cargan las entradas MOS de la etapa siguiente y, en post-layout, los parásitos extraídos del circuito completo. En la referencia aislada se aplican 10 fF en S y Cout. Generador de bancos (referencia histórica) · Manifiesto PDK (referencia histórica)

DC barre 16 valores de A × 16 de B × 2 de Cin mediante puntos de operación. El evaluador deriva el resultado con la suma entera A + B + Cin y verifica los cinco bits. También verifica cada acarreo interno sumando los bits menos significativos. Para transitorio se usan flancos PWL de 100 ps, paso máximo de 10 ps, estados de 20 ns y cuatro lotes de 25 transiciones. Los cambios multientrada incluyen flancos alineados y desfases sucesivos de 120 ps en ambos órdenes. El banco generado por Xschem verifica el lote 02. El banco aislado del Full Adder usa estados de 12 ns. Evaluador (referencia histórica) · Incidencias y correcciones (referencia histórica)

Los límites de nivel asentado son −0.05 a 0.36 V para LOW y 1.44 a 1.85 V para HIGH. Se exige cumplirlos durante 1 ns antes del primer flanco y en el último nanosegundo del estado, con un margen de 100 ps respecto al reinicio siguiente. Se registran los cruces interpolados de 0.9 V, el ancho y el extremo de cada pulso, los retardos con una sola entrada activa desde su cruce de 0.9 V y el asentamiento desde el inicio del primer flanco. Los ocho vectores dirigidos `111 → 101` fijan A0 y Cin a uno, bajan solo B0 y cubren ambas polaridades de propagación de FA1–FA3 en todas sus combinaciones. Se incluyen la transición inversa, la caída de A0 y casos bloqueados con AB igual a 00 o 11. Bancos y estímulos (referencia histórica)

## Verificación eléctrica

DC pasó **512/512** combinaciones tanto pre como post-layout. Considerando las cinco salidas, VOL máximo fue de 30.56 nV pre y 44.16 nV post. VOH mínimo fue de 1.7999999806 V pre y 1.7999999501 V post. El banco Xschem pasó las 25 transiciones del lote 02. Sus 100 230 muestras tienen tiempos y entradas idénticos a los del banco SPICE para ese lote, con una diferencia máxima de 4.384 µV en las señales medidas. DC pre (referencia histórica) · DC post (referencia histórica) · [Evaluación pre](<../../../../../../04_Documentacion/Evidencias/DEC38/reproduccion/resultados_pre.json>)

El banco original de 88 transiciones del Full Adder reprodujo **0.321813 ns pre y 2.089645 ns post** para `111 → 101`, con formas de onda completas idénticas por SHA-256. En la repetición histórica post-layout, C1 cruza hacia abajo a 0.305 ns y C2 hacia arriba a 2.389 ns desde el inicio del flanco. Cout cae a −8.66 mV antes de recuperar HIGH. El banco abreviado de dos transiciones, con la misma carga y flanco pero otra secuencia, midió 0.327906 ns pre y 2.127790 ns post. Repetición histórica (referencia histórica) · Gráfica del banco abreviado (referencia histórica)

Las **100/100 transiciones** cumplieron en pre y post-layout, tanto en las cinco salidas como en los tres acarreos internos, durante las ventanas asentadas. El máximo de asentamiento pasó de 2.758 ns en Cout a 9.076 ns en S3. Para los 16 patrones de propagación por las cuatro etapas, el mayor retardo Cin → Cout fue de 1.437 → 6.440 ns en subida y de 1.132 → 3.701 ns en bajada. Resultados post (referencia histórica) · Medidas pre/post (referencia histórica) · [Propagación de Cin](<../../../../Magic/etapa11_20261124T052902Z_RCA4/20261124T054525Z_r03/RCA4_propagacion_Cin.svg>)

| Trayecto desde Cin | Subida de acarreo máxima, pre → post (ns) | Bajada de acarreo máxima, pre → post (ns) |
|---|---:|---:|
| C1 | 0.354 → 1.734 | 0.264 → 0.872 |
| C2 | 0.752 → 3.614 | 0.562 → 1.925 |
| C3 | 1.151 → 5.551 | 0.860 → 3.008 |
| Cout | 1.437 → 6.440 | 1.132 → 3.701 |

### Propagación del glitch de FA0

En el caso 64, A = `1011`, B cambia de `0101` a `0100` y Cin = 1. Solo cae B0. El resultado asentado cambia de `10001` a `10000` y Cout debe seguir en HIGH. El pulso bajo cruza cada acarreo y se ensancha hasta Cout. S0 realiza su flanco correcto y S1–S3 muestran pulsos altos durante la conmutación. Los tiempos de la tabla se miden desde el primer flanco de entrada. [Vectores del lote 02](<estimulos_RCA4_02.csv>) · Gráfica del caso 64 (referencia histórica)

| Señal | Ancho a 0.9 V, pre → post (ns) | Cruces post (ns) | Extremo post (V) | Asentamiento post (ns) |
|---|---:|---:|---:|---:|
| C1 | 0.367 → 2.636 | 0.939, 3.574 | 0.01171 | 4.582 |
| C2 | 0.432 → 3.447 | 1.991, 5.438 | 0.01231 | 6.506 |
| C3 | 0.509 → 4.294 | 3.075, 7.369 | 0.00719 | 8.504 |
| Cout | 0.518 → 4.490 | 3.768, 8.258 | −0.00297 | 8.406 |
| S0 | — | 2.554 | — | 2.776 |
| S1 | 0.063 → 1.910 | 2.237, 4.147 | 1.70978 | 4.375 |
| S2 | 0.228 → 2.763 | 3.307, 6.070 | 1.81098 | 6.296 |
| S3 | 0.344 → 3.616 | 4.406, 8.022 | 1.82924 | 8.250 |

El ancho de Cout aumenta 3.973 ns entre modelos para el caso 64. La amplitud de su excursión desde el nivel ideal de 1.8 V es 1.803 V post-layout. En los 100 vectores se registraron 28 pulsos en Cout pre y 16 post al umbral indicado. El mayor ancho de Cout del conjunto fue de 2.109 ns pre en un cambio multientrada y de 4.490 ns post en el caso 64. Las transiciones multientrada pueden atravesar códigos intermedios y la tabla conserva la clase de cada evento. [Cruces pre](<../../../../Magic/etapa11_20261124T052902Z_RCA4/20261124T054525Z_r03/RCA4_pre_cruces.csv>) · [Cruces post](<../../../../Magic/etapa11_20261124T052902Z_RCA4/20261124T054525Z_r03/RCA4_post_cruces.csv>) · [Pulsos comparados](<RCA4_comparacion_pulsos.csv>) · [Medidas dirigidas](<hazards_dirigidos_medidas.csv>)

Los glitches pueden producir lecturas erróneas durante la conmutación, incluso en Cout cuando su valor lógico inicial y final es HIGH. El cierre de la actividad se basa en la aritmética asentada y el flujo de verificación del PDF, que carece de un criterio de operación libre de hazards o de un límite de retardo. Los 9.076 ns corresponden al máximo observado entre los vectores y la condición TT ensayados.

## Verificación física

Magic reportó **0 violaciones** con `drc(full)` en las seis definiciones y una envolvente de 913.010 × 47.550 µm para RCA4. Las cinco definiciones descendientes coinciden por contenido con las copias verificadas de la Etapa 10. La extracción para LVS conserva la jerarquía. Para post-layout se aplanó una copia en memoria y se usó el estilo `ngspice()` con capacitancia, acoplamiento y resistencias distribuidas, con umbrales de exportación cero. Contiene **168 MOS, 1320 resistencias y 917 entradas capacitivas**. Cada acarreo cuenta con 16 nodos unidos por R, ocho terminales de MOS y 25 entradas capacitivas asociadas. Layout (referencia histórica) · DRC (referencia histórica) · Extracción LVS (referencia histórica) · Log RC (referencia histórica) · Netlist RC (referencia histórica)

Netgen, con `sky130A_setup.tcl`, obtuvo coincidencia única del RCA4. El nivel superior contiene cuatro Full Adder, 19 redes y 16 puertos. El cotejo adicional confirmó los 84 PMOS y 84 NMOS, su W/L, `nf`, `mult` y conexiones de cuerpo al riel correspondiente en la referencia y ambas extracciones. Las difusiones y el intercambio fuente/drenador se rigen por el setup del PDK. LVS integrado (referencia histórica) · [Inventario de MOS y redes de acarreo](<../../../../Magic/etapa13_20261124T062204Z_CMP4/referencias/control_fisico.json>)

KLayout 0.30.12 confirmó RCA4 como única celda superior, sus cuatro instancias de FULL_ADDER, los 16 puertos en M3, las capas hasta M4, 168 canales MOS y 64 contactos de pozo N y 64 de sustrato. Las cinco definiciones descendientes coincidieron con el GDSII de referencia del Full Adder en geometría, capas, texto e instancias. El SHA-256 del GDSII de entrega es `2f62d3ea1e00797180de9b146057d449e1ddea3f6605880fb2c8f489da0e5c75`. GDSII (referencia histórica) · Inventario KLayout (referencia histórica) · [Captura](<../../../../Magic/etapa11_20261124T052902Z_RCA4/20261124T054525Z_r03/fisico/RCA4_klayout_aprobado.png>)

## Reproducción y cierre

La corrida principal `20261124T054525Z_r03` y la independiente `20261124T054525Z_reproduccion`, del 23 de noviembre de 2026 hora local, generaron referencias, puntos DC, formas de onda pre y LVS idénticos. Los GDSII coinciden en sus 4241 registros al excluir fechas. Los inventarios de KLayout coinciden. Cinco capacitancias del netlist RC cambiaron por redondeo hasta 0.00001 fF. El mayor cambio de tensión entre formas de onda post-layout fue de 2.634 µV y el mayor cambio entre las medidas de tiempo fue de 0.000281 ps. Cotejo independiente (referencia histórica) · Traza principal (referencia histórica) · Traza independiente (referencia histórica)

Entorno de las corridas finales con open_pdks 1.0.607, Xschem 3.4.8RC, Ngspice 47, Magic 8.3.681, Netgen 1.5.323 y KLayout 0.30.12. Se usaron `PDK_ROOT=/usr/local/share/pdk` y `PDK=sky130A`. Los bancos se ejecutaron con un hilo OpenMP por proceso. Las trazas conservan comandos, directorios, fechas UTC y códigos de salida. Para una reproducción nueva, `bash scripts/reproducir.sh` genera una carpeta fechada y ejecuta hasta la exportación. `bash scripts/klayout.sh RUTA_DE_CORRIDA aprobado` inspecciona el GDSII con interoperabilidad WSL. Entorno por SHA-256 (referencia histórica) · [Códigos de salida](<../../../../../../04_Documentacion/Evidencias/DEC38/reproduccion/codigos.txt>) · Reproducción (referencia histórica) · Incidencias (referencia histórica)

La actividad 14 queda **COMPLETA** para los requisitos del PDF y la Etapa 11. [Matriz de cumplimiento](MATRIZ.md) · Manifiesto de entrega (referencia histórica)
