# Limitaciones analógicas · RING5, OPAMP_2STAGE y CURRENT_SOURCE

Páginas 1 (§1 pasos 2, 5, 6, 7 y 8) y 2 (§IV) del PDF. Los resultados proceden de las revisiones definitivas. Las copias de evidencia conservan su SHA-256 y la ubicación original figura en el [registro de procedencia](Registros/ORIGEN_EVIDENCIAS.csv). [Alcance del PDF docente](<../../../../04_Documentacion/REQUISITOS_PDF.md>)

## H-10 · RING5, actividad 33

Revisión `20261127T035756447924365Z_principal`. Cinco inversores forman el lazo N1–N5. Tres inversores iguales en paralelo, excitados por N5, forman una sola etapa lógica de buffer y conducen OUT. El buffer aísla la carga externa en parte. Sus entradas y el ruteo cargan N5.

| Nominal · TT, 1.8 V, 27 °C, 10 fF en OUT | Pre-layout | Post-layout RC |
|---|---:|---:|
| Frecuencia del lazo (GHz) | 3.078926 | 1.477865 |
| Periodo (ps) | 324.789 | 676.652 |
| Retardo medio del inversor del lazo (ps) | 32.479 | 67.665 |
| OUT mín. / máx. (V) | −0.040 / 1.743 | −0.024 / 1.828 |

Los periodos usan cruces ascendentes de N5 a VDD/2 (0.9 V) después de 33 ns. Se cotejó T/10 con las sumas de los retardos de subida y bajada, medidos por cruce de entrada y salida de cada inversor. El RC reduce 52.00 % la frecuencia. Los cinco nodos internos y OUT cruzan ambos umbrales 10–90 % (0.18 y 1.62 V) en condición nominal. [Comparación](Evidencias/33/comparacion_pre_post.csv) · [Retardos pre](Evidencias/33/pre/C_pos/retardos.csv) · [Retardos post](Evidencias/33/post/C_pos/retardos.csv)

La simulación parte del punto de operación. Con VDD constante el inicio observado fue 0.934/1.700 ns (pre/RC). Con rampa hasta 2.1 ns, 2.129/2.526 ns. Con pulsos de ±1 µA en N5 se midieron 0.310/1.130 ns (positivo) y 0.468/0.805 ns (negativo). La corriente vuelve a 0 A a 0.140 ns, mucho antes de la ventana estacionaria. El criterio es el primer cruce de N5 que abre cinco ciclos consecutivos con excursión 10–90 % y periodo dentro de ±2 % del final. En los cuatro casos se sostuvo la oscilación. Los tiempos de arranque se obtienen de un modelo determinista cuyo equilibrio puede depender de simetría, residuo numérico, condiciones de alimentación y perturbación. El arranque en silicio también depende de desajuste y ruido. [Informe original](Evidencias/33/INFORME.md) · [Ondas de arranque](Evidencias/33/arranque_pre_post.svg) · [Convergencia](Evidencias/33/convergencia.csv)

| Carga OUT | Frecuencia del lazo pre / RC (MHz) | Máximo OUT pre / RC (V) | Excursión 10–90 % en OUT |
|---:|---:|---:|---|
| 1 fF | 2979.13 / 1455.12 | 1.885 / 1.849 | Sí en ambos |
| 10 fF | 3078.93 / 1477.87 | 1.743 / 1.828 | Sí en ambos |
| 50 fF | 3087.97 / 1497.22 | 0.650 / 1.036 | El máximo queda bajo 1.62 V en ambos |
| 100 fF | 3082.01 / 1494.70 | 0.432 / 0.637 | El máximo queda bajo 1.62 V en ambos |

A 50 y 100 fF el lazo sigue oscilando, pero el máximo de OUT cae al aumentar C, en concordancia con el tiempo de carga disponible en cada semiciclo. La carga altera poco la frecuencia del lazo y degrada sobre todo la excursión de OUT. Con 100 fF ni siquiera se alcanza 0.9 V en OUT. [Barrido pre](Evidencias/33/pre/resumen.csv) · [Barrido RC](Evidencias/33/post/resumen.csv) · [Gráfica](Evidencias/33/efecto_carga.svg)

### H-25A-01 · Clasificación B, abierto

Según el informe de 25B, los intervalos publicados de VGS y VDS para los modelos `nfet_01v8` y `pfet_01v8` son 0…+1.95 V y −1.95…0 V, respectivamente. VGS = VG − VS y VDS = VD − VS según los terminales D/G/S/B declarados. Los extremos de las tablas se obtienen entre los 16 MOS y las muestras guardadas de la corrida indicada en 25B. Magnitud y polaridad son criterios independientes. [Evaluación de 25B](Evidencias/33/25B/INFORME_EVALUACION_RING5.md) · [Datos terminales de 25A](Evidencias/33/25A/RING5_TENSIONES_TERMINALES.csv)

| VDD y modelo | Máx. absoluto VGS / VDS (V) | MOS fuera del intervalo de VGS / VDS |
|---|---:|---:|
| 1.80 V pre | 1.936780 / 1.936780 | 12 / 12 |
| 1.80 V RC | 1.888187 / 1.885349 | 12 / 15 |
| 1.85 V pre | 1.987144 / 1.987144 | 12 / 12 |
| 1.85 V RC | 1.938291 / 1.935361 | 12 / 15 |

A 1.8 V, el pre mostró mínimos NMOS de −0.117210 V y máximos PMOS de +0.136780 V en VGS y VDS, considerando los extremos por señal y tipo. En RC nominal VGS/VDS llegaron a −0.070221/−0.070074 V en NMOS y +0.089122/+0.084055 V en PMOS. Son excursiones más allá del extremo de 0 V, también observadas en régimen estacionario. En nominal las magnitudes permanecen por debajo de 1.95 V. A 1.85 V el pre alcanza +1.987144 V (NMOS) y −1.964529 V (PMOS), con exceso máximo de 37.144 mV. En RC a 1.85 V aún se observa inversión de polaridad, con magnitudes menores de 1.95 V. VBS respecto de S declarada se mantuvo dentro del intervalo publicado. VGD y VBD se conservan como diagnósticos. [Contraste D/S](Evidencias/33/25B/Registros/RING5_REFERENCIA_D_S.csv) · [Medidas y tiempos](Evidencias/33/25A/INFORME_TENSIONES_RING5.md)

El modelo de canal contempla régimen inverso. La geometría, parasitismo y referencias locales de las junturas influyen en ese régimen. Las fuentes guardadas no determinan plenamente su consecuencia física ni la exactitud del ajuste durante las excursiones. La evidencia acredita el objetivo académico de oscilación y retardos en el banco. La calificación de fiabilidad para fabricación requeriría límites aplicables de repetición, juntura y óxido, así como datos que vinculen las excursiones con esos límites.

## H-11 · Amplificador operacional CMOS, actividad 32

Revisión `20261127T032118198076986Z_principal`. La primera etapa usa un par diferencial NMOS M1/M2 con espejo PMOS M3/M4 y salida N1. La segunda usa M7 PMOS de fuente común con sumidero NMOS M8. El MIM de compensación Miller entre N1 y VOUT es de 22 × 22 µm y 982.502 fF. IREF = 4 µA llega desde una fuente ideal externa desde VDD. Los espejos del DUT distribuyen esa referencia a sus ramas. La prueba requiere IREF suministrada y deja su generación autónoma fuera de alcance. [Informe original](Evidencias/32/INFORME.md) · [Datos de polarización RC](Evidencias/32/post/mos_reposo.csv)

| Magnitud · TT, 1.8 V, 27 °C, IREF 4 µA y CL 100 fF | Pre-layout | Post-layout RC |
|---|---:|---:|
| Ganancia diferencial abierta (dB) | 79.959 | **79.879** |
| UGB abierta (MHz) | 11.145 | 11.031 |
| Cruce de lazo en seguidor (MHz) | 11.095 | 10.964 |
| Margen de fase (°) | 70.94 | **69.09** |
| Margen de ganancia (dB) | 12.73 | 12.44 |
| Ganancia cerrada a 1 MHz (V/V) | 0.99756 | 0.99782 |
| Ancho de banda cerrado (MHz) | 19.218 | 20.324 |
| ICMR y ventana de seguidor (V) | 0.870–1.315 | **0.870–1.315** |
| Excursión saturada con VCM = 1.03 V (V) | 0.180–1.640 | 0.180–1.640 |
| Slew rate efectivo de escalón grande, + / − (V/µs) | +8.17 / −7.97 | +8.11 / −7.87 |
| Corriente de VDD incluida IREF (µA) | 42.019 | 41.944 |
| Potencia de VDD incluida IREF (µW) | 75.64 | 75.50 |

La ganancia abierta se mide por excitación diferencial AC independiente en el punto de operación del seguidor, con señales opuestas de 0.5 V de normalización. Su UGB se lee cuando la magnitud de la ganancia diferencial es unitaria. La respuesta cerrada mide VOUT/VINP con realimentación. El cruce de lazo mide 0 dB de T = −VOUT/VINN con una fuente AC serie en la realimentación. El margen de fase se obtiene de 180° más la fase de T al cruce y el de ganancia del nivel de T al cruzar −180°. Se comprobó un cruce nominal. [Datos pre/post](Evidencias/32/comparacion.csv) · [Abierta](Evidencias/32/bode_abierto.svg) · [Lazo](Evidencias/32/bode_lazo.svg) · [Cerrada](Evidencias/32/bode_cerrado.svg)

A **1 pF**, con el mismo TT nominal, RC da **58.04°** de margen de fase, 11.54 dB de margen de ganancia y 10.536 MHz de cruce. Queda por debajo de la preferencia nominal de 60°. En el conjunto PVT ensayado con 100 fF se conservó un cruce y GM >12 dB. La evidencia establece estabilidad de las configuraciones y puntos ensayados. La extrapolación a otras ganancias de lazo, cargas, referencias y PVT queda por validar. [PVT y cargas](Evidencias/32/pvt_carga.csv)

El ICMR se barre con salida objetivo fija y la excursión se obtiene con modo común fijo. La ventana de 0.870–1.315 V se exige en seguidor con error de seguimiento ≤5 mV y todos los MOS en saturación BSIM4. Ambos rieles quedan fuera de la excursión útil medida. La disposición ABBA, de paso uniforme en par diferencial y espejo, alinea los centroides horizontales y ayuda frente a gradientes espaciales. Hay asimetría residual en rutas y no se instalaron dummies. La comprobación geométrica y el offset sistemático RC de +0.558 mV dejan pendiente cualquier caracterización estadística de matching, desajuste y ruido. [Barrido del seguidor](Evidencias/32/post/seguidor.csv) · [Inventario físico](Evidencias/32/fisico/klayout.json) · [Layout e incidencias](Evidencias/32/INFORME.md)

## H-18 · Diferencias de extracción, actividad 31 y fichas relacionadas

En CURRENT_SOURCE `20261127T025526509781999Z_principal`, Magic extrajo C, acoplamiento y R distribuida con `cthresh 0`, `rthresh 0` y umbrales cero para `extresist`. La corrida independiente `20261127T025526510024878Z_reproduccion` conservó la extracción original y la copia orientada para simulación. El GDSII principal y el independiente tienen identidad binaria (`41a2f98dfeff04dc2da3c294c0e3ba204e563c69615d32b1ec6b81d8f3a7e60a`). Las redes RC tienen identidad de top y puertos al reducir, con diferencias de segmentación, valores o nombres internos descritas por el cotejo. [Informe original](Evidencias/31/INFORME.md) · [Cotejo de huellas](Registros/COTEJO_EXTRACCIONES.csv) · [Registro de red](Evidencias/31/fisico/conectividad_rc.json)

| Verificación | Interpretación aplicada |
|---|---|
| Identidad binaria | SHA-256 igual acredita los mismos bytes. El RC principal da `a7c80471c9eb9857198897ae526fe51523e30546ec7a8be78849e7d720efcc38` y la reproducción `9d5386db37b26ed6d23bd6cf9fdb85fed5ec2aad9ea5f862a28ae096d22a4ed3`. También cambian las huellas de las copias `_RC_sim`. |
| Identidad geométrica | Coteja figuras, capas y jerarquía a resolución de GDSII. Un cambio únicamente en las fechas BGNLIB/BGNSTR puede cambiar el SHA del GDSII con las mismas figuras. En actividad 31 los GDSII comparados por el informe coinciden también por bytes. |
| Conectividad reducida | Al unir segmentos unidos por R se recuperan VBIAS, VOUT, VDD y GND y el PMOS W/L 8/2 µm, nf=1 y mult=1. La firma conserva la interfaz y D/G/S/B conforme a la permutación aceptada. El modelo distribuido de pequeña señal conserva cada R y C. |
| Segmentación resistiva y nombres | Las 230 R y 65 C coinciden en conteo. Cambios de partición, simplificación y nombres de nodos internos producen un netlist distinto. Un nombre local identifica un segmento de esa corrida. `_RC_sim` orienta D/S del PMOS y sus parámetros asociados para la lectura BSIM4 del banco. |
| Equivalencia eléctrica ensayada | El cotejo independiente registró 714 500 campos y conformidad de métricas, geometría, DRC y LVS. Usa tolerancia relativa 0.001 más tolerancias absolutas por unidad (p. ej. 1e−12 A para corriente y 1e−3 Ω para resistencia) con `math.isclose`. El resultado describe los bancos y métricas comparados. |

La documentación usa **C** en 1–9 y 30 para capacitancia extraída. Usa **RC distribuida** donde la simulación incorpora R de segmentos y C. El netlist y el registro de **dispositivos para LVS** tienen acceso propio. PREDEC_AB conserva la extracción de dispositivos de la subcelda. La tabla de cotejos se enlaza desde las fichas 10, 12–20, 27–29 y 31–33 que tienen diferencias RC registradas. En 28, 29 y 32 hay incluso pares con conteos distintos de R, con firma reducida coincidente. En 17–20, 27, 31 y 33, entre otros, coincidir en conteos y firma admite diferencias en bytes. Las fichas conservan las extracciones de cada revisión identificada y el alcance del cotejo se lee por par en el CSV. [Cotejo de extracciones](Registros/COTEJO_EXTRACCIONES.csv) · [Cotejo eléctrico de 31](Evidencias/31/cotejo_reproduccion.log) · [Tolerancias](Evidencias/31/scripts/comparar.py)
