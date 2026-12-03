# Incidencias técnicas de la entrega

## Combinacionales

Los pulsos se cotejaron con las tablas dirigidas y la definición de cruce de cada informe. El PDF pide las funciones de aritmética y comparación, y los ocho pasos. Las medidas reflejan riesgos durante la conmutación; el resultado asentado conserva la tabla.

| Actividad | Vector y medición | Consecuencia |
|---|---|---|
| 7 · XNOR2 | 00→11, 1.8 V TT 27 °C, 10 fF. Por debajo de 1.44 V durante 407.71 ps pre y 677.88 ps post, con mínimo post −6.09 mV. | Evento multientrada que altera momentáneamente la salida alta prevista. |
| 13 · Full Adder | 111→101. Cout bajo 2.08964 ns post a 0.9 V, tras la caída de C1 a 305.35 ps y antes de consolidar la rama C2, que cruza a 2389.05 ps. Mayor pulso S post en 111→100, mínimo −18.15 mV. | Cout debe seguir HIGH al final. Los pulsos corresponden a reconvergencia. |
| 14 · RCA4 | Caso 64, A=1011, B=0101→0100 y Cin=1. Cout 0.518→4.490 ns por debajo de 0.9 V, C1/C2/C3 2.636/3.447/4.294 ns post. | Propaga el hazard de FA0 y puede activar brevemente S1–S3. Aritmética asentada correcta. |
| 15 · CMP2 | Caso 15, A=00→10, B=11. LT bajo 0.388→2.907 ns, mínimo post 1.890 mV y cruces 1.585/4.491 ns. | Cero salidas por encima de 0.9 V en la ventana. A<B al inicio y al final. |
| 16 · CMP4 | LT post 3.147 ns con glitch en bloque alto (caso 0) y 3.141 ns con EQ_H=1 (casos 3–4). Con prioridad alta, casos 5–6 conservan salida >1.794 V. Caso 7, GT post 3.189 ns. | Propagación condicionada por la jerarquía. Exclusión mutua acreditada en los estados asentados. |

También se conservan los registros de ventanas cero/multiactivas de DEC38. Las características y tiempos de propagación son de la transición, carga y PVT ensayados. [Datos de salida](RECALCULO_DIGITAL.csv) · [Rutas de tablas, logs y gráficas](HALLAZGOS.csv)

## Secuenciales

- **SR, 17.** En S=R=0 y sin inicialización artificial las salidas parten cerca de 0.815 V y resuelven 01 pre y 10 post antes del primer RESET. En S=R=1 ambos Q son bajos y la liberación simultánea es indeterminada. Los SET/RESET dirigidos recuperan ambos estados y se guardaron 998.8 ns por estado en el HOLD largo.
- **DFF, 18.** La validación maestro-esclavo exige captura con flanco ascendente y retención. La rejilla de 178 puntos por modelo guarda el último fallo y el primer punto válido. Para hold post se informa −0.4 y −0.3 ns según el bit. HIGH y LOW pasan por primera vez a 2.5 ns post en la malla. Las fases internas y 56 ensayos de race-through se conservaron. Un solape de niveles internos observado por encima de 0.54 V duró hasta 74.7 ps post, mientras que ni DFF Q/Qbar ni S/R cruzaron simultáneamente 0.9 V en la secuencia definitiva.
- **JK, 19.** Las 17 capturas y pulsos HIGH de 65 ns sustentan un toggle por flanco en TT. El pulso interno durante SET alcanza 2.022 ns post en D_JK después del cierre del maestro. Dos ensayos SPARSE exploratorios parten cerca de metaestabilidad; se documenta la recuperación dirigida y el barrido KLU con inicialización. Primer setup válido más exigente 1.5 ns (K capturando 1), primer HIGH/LOW válido 2.5 ns. Los hold negativos se miden al cruce externo bajo el criterio temporal del banco.
- **Contador, 20.** RESET síncrono activo en HIGH y cuatro JK con reloj común. La secuencia reserva dos capturas de RESET y lo libera en LOW. A 26 ns (38.46 MHz) se verifican dos vueltas, pausas y reinicios. La separación mínima de fases EN_M/EN_S en RC fue 1.143/1.203 ns. A 9 ns, Q3 cruza tres veces durante 0111→1000 pese al código final correcto. HIGH=3/LOW=13 ns pierde el primer incremento y HIGH=13/LOW=1 ns pierde la segunda captura. A 13 ns pasó la combinación 5/8 ns en el barrido reducido. Es una malla experimental en TT, 1.8 V, 27 °C y 10 fF por Q.

Los resultados de captura, retención y cruces se distinguen por criterio en el análisis de cada actividad. [Recálculo secuencial](RECALCULO_SECUENCIAL.csv) · Rutas a las matrices y evidencias (referencia histórica)

## Polarización, regiones y segmentación

En 27–29 el punto de operación común permite atribuir los cambios a parasitismo bajo el mismo estímulo. En 28 la región de triodo del PMOS es intencional. En 29 el efecto de cuerpo y la triodización con sobrecarga aparecen en tablas BSIM. En 30 se comparan (V_{DS}-V_{DSAT}) y el margen de canal largo en op.csv, además de la respuesta a IREF. En 31 el criterio de ±1 % está separado del cruce BSIM VSD−Vdsat. La orientación D/S de los decks `_RC_sim` de 29/31/32 explica el signo de los observables internos. En las corridas independientes de 31 los 230 R y 65 C y la firma de red reducida coinciden, pero cambian segmentos o nombres y las métricas concuerdan dentro de tolerancias. Registro de red (referencia histórica) · Cotejo (referencia histórica)

**Fila Vth de actividad 31.** El texto `| |Vth| BSIM4 (V) | 1.0452 | 1.0453 |` divide una celda. Los datos originales de `comparacion_pre_post.csv`, fila `vth_mag_BSIM_V`, son 1.0451807280128607 V pre y 1.045332748274799 V post. La diferencia es 0.152020261938 mV. La redacción propuesta usa «Magnitud de Vth BSIM4 (V)» en la primera columna. [Hallazgo H-08](HALLAZGOS.csv)

## Amplificador operacional de dos etapas

El diferencial NMOS con espejo PMOS produce N1; la segunda etapa M7/M8 es un PMOS de fuente común con sumidero NMOS. El deck físico contiene el MIM de 22×22 µm entre N1 y VOUT y la medición de compensación da 982.5 fF. IREF ideal de 4 µA se aplica externamente desde VDD. La arquitectura integrada incluye el establecimiento de sesgos a partir de la rama de referencia. El banco guarda en DC la condición de reposo en seguidor y prueba separado el diferencial abierto y el lazo cerrado por inyección serie.

En TT, 1.8 V, 27 °C, 100 fF, RC da 79.879 dB abiertos, PM 69.092° y cruce 10.964 MHz. La excursión saturada a VCM fijo es 0.180–1.640 V y la ventana de seguimiento con error ≤5 mV y saturación de todos los MOS es 0.870–1.315 V. La tabla PVT con 100 fF conserva un cruce y GM >12 dB en las esquinas ensayadas. A 1 pF, PM 58.04° y GM 11.54 dB, con margen menor que la preferencia nominal de 60°. En el layout ABBA las dos ramas tienen centroides horizontales alineados, con taps, MIM y ruteo físico comprobables. El alcance de matching cubre esa simetría geométrica y gradientes de primer orden. Quedan fuera del ensayo dispersión aleatoria, ruido y la realización física de IREF. Criterios y evidencias (referencia histórica)

## RING5

El anillo de cinco inversores, más tres inversores en paralelo de buffer, sostuvo oscilación con VDD fija, rampa y perturbaciones de ambos signos. La fuente de perturbación llega a 0 A tras 0.140 ns. La comparación nominal usa la misma carga de 10 fF y la ventana tardía. Se cotejaron `periodos.csv`, `retardos.csv` y las pruebas de convergencia, incluyendo Trap/Gear y paso fino. El retardo T/10 concuerda con la suma de retardos dentro del anillo. El arranque determinista depende de desequilibrio y tolerancias, y el informe conserva el tiempo y definición del criterio. Los GDSII principal e independiente cambian solo BGNLIB/BGNSTR. Cotejo GDS (referencia histórica)

| Carga OUT | Máximo pre | Máximo post RC | Lectura |
|---|---:|---:|---|
| 10 fF | 1.743 V | 1.828 V | Cruza ambos umbrales 10–90 % |
| 50 fF | 0.650 V | 1.036 V | No alcanza 90 % de 1.8 V |
| 100 fF | 0.432 V | 0.637 V | No alcanza 90 % de 1.8 V |

A **1.85 V** se restaron pares simultáneos del RAW pre, según el orden D/G/S/B exportado por Xschem. Se identificaron las 16 instancias y se evaluaron 80 magnitudes. Para NMOS, máximos VGS y VDS de 1.986311 V; para PMOS, mínimos VGS y VDS de −1.963405 V. El mayor |VGD| fue 1.977700 V. VBS vale 0 en ambos tipos y los extremos de VBD están en el CSV. El cotejo usa el rango publicado de VGS y VDS por tipo, con magnitud máxima 1.95 V. VGD y VBD se guardan como diagnósticos; el documento de SkyWater publica rangos explícitos para VGS, VDS y VBS. Datos por dispositivo (referencia histórica) · [Detalles de los modelos SKY130](https://skywater-pdk.readthedocs.io/en/main/rules/device-details.html)

El RAW post conserva VDD externo, N1–N5, OUT e i(VVDD). Los 16 MOS usan nodos de segmento como N5.t4, GND.t9 y VDD.t13. Esos terminales no están guardados; la tensión de un nodo físico de observación no sustituye la tensión local del transistor. En Etapa 25 se requiere adquirir todas las D/G/S/B de los 16 MOS RC simultáneamente a TT/27 °C/10 fF, en 1.8 y 1.85 V. Para cada dispositivo, registrar extremos firmados, instante, duración fuera de rango, VGS/VGD/VDS/VBS/VBD, arranque y estacionario, mapeo RC, intervalos con D/S invertidos e hipótesis del BSIM. Usar el mismo VDD/PWL, paso fino (≤2 ps y repetir con 1 ps), y cotejar trap/Gear. Reportar cobertura de muestras en el instante del máximo, identificación de modelo y límites por terminal. [Banco, netlist y RAW en el índice de evidencias](HALLAZGOS.csv)
