# Oscilador CMOS en anillo RING5 · Actividad 33

**COMPLETA · Etapa 23 · Revisión `20261127T035756447924365Z_principal`.** En TT a 1.8 V, 27 °C y 10 fF en OUT, RING5 sostuvo **1.477865 GHz post-layout RC** con un periodo de **676.652 ps** y un retardo medio de **67.665 ps por etapa**. Magic, Netgen y KLayout verificaron el layout y la reimportación del GDSII. La reproducción independiente satisfizo 488 cotejos. [Matriz](MATRIZ.md) · [Comparación numérica](20261127T035756447924365Z_principal/comparacion_pre_post.csv) · [Cotejo](cotejo_reproduccion.csv)

La página 2, sección IV, fila 33 del PDF oficial pide «Oscilación y retardos de propagación». El flujo de la página 1 aplica los ocho pasos. La cantidad de etapas, la carga de observación y las tolerancias son decisiones de esta revisión. [PDF y procedencia](referencias/PROCEDENCIA.md)

## Arquitectura

El lazo sigue `N5 → S1 → N1 → S2 → N2 → S3 → N3 → S4 → N4 → S5 → N5`. Cada S es un INV de la actividad 1, con NMOS y PMOS de 0.42/0.15 µm y cuerpos unidos a sus rieles. Los puertos de RING5 son VDD, GND y OUT. El buffer es una etapa lógica inversora con tres copias de INV en paralelo. Cada una recibe N5 y contribuye a la corriente de OUT. El lazo tiene cinco etapas y el macro tiene ocho celdas INV, con 16 transistores. Cext se coloca exclusivamente en OUT. [Esquema](diseno/RING5.sch) · [Símbolo](diseno/RING5.sym) · [Vista de Xschem](20261127T035756447924365Z_principal/xschem/RING5.svg)

Durante el diagnóstico a 10 fF, las variantes con una, dos, tres y cuatro copias en paralelo entregaron aproximadamente 0.884, 1.486, 1.743 y 1.819 V de máximo en OUT. Con cuatro copias también aumentó la carga de N5 y su máximo cayó a 1.668 V. Tres copias alcanzaron los umbrales 10–90 % con margen en ambos nodos. Se probaron igualmente buffers en cascada. La estructura paralela seleccionada usa geometrías idénticas y una sola transición lógica entre N5 y OUT. El de tres etapas y el de cinco con 10 fF directos presentan frecuencia medible y fallan el criterio de excursión completa. Con respecto al anillo de cinco etapas sin buffer y sin C externa, el buffer con 10 fF cambió la frecuencia en -20.24 %. El ensayo de 10 fF conectado directamente al lazo muestra el efecto de cargar un nodo interno. Diagnóstico conservado (referencia histórica) · [Variantes pre-layout](20261127T035756447924365Z_principal/pre/resumen.csv)

| Arquitectura pre-layout | MHz | Periodo (ps) | Máximo de observación (V) | Cumple excursión del lazo |
| --- | --- | --- | --- | --- |
| 3 etapas y buffer | 4855.855 | 205.937 | 1.332 | no |
| 5 etapas y buffer | 3078.926 | 324.789 | 1.743 | sí |
| 7 etapas y buffer | 2298.709 | 435.027 | 1.829 | sí |
| 5 etapas, sin buffer ni C externa | 3860.219 | 259.053 | 1.935 | sí |
| 5 etapas, sin buffer y 10 fF en el lazo | 2165.816 | 461.720 | 1.480 | no |

## Equilibrio, ganancia y retardo

Con un número impar de inversores, una transición que recorre el lazo regresa invertida. La VTC sí permite un equilibrio analógico intermedio. El barrido DC del inversor de esta revisión situó el cruce Vin = Vout en 0.831729 V y la pendiente en el cruce en -17.600 V/V. La caracterización de la actividad 27 midió su máximo de ganancia cerca de 0.8191 V. [VTC y transitorio FO1](20261127T035756447924365Z_principal/inversor_fo1.svg) · [Actividad 27](referencias/PROCEDENCIA.md)

En una linealización ilustrativa con etapas idénticas de un polo, $H(s)\;=\;-A_0/(1+s\tau)$. Para $N$ impar, la fase de $H(j\omega)^N$ alcanza 0° módulo 360° cuando cada polo aporta $\pi/N$ de retardo. Entonces $\omega\tau=\tan(\pi/N)$ y una perturbación crece si $A_0\cos(\pi/N)>1$. Para cinco etapas el umbral de ese modelo es $A_0>1.236$. La ganancia DC medida indica una transición fuerte alrededor del equilibrio. El criterio exacto depende de la ganancia y fase a frecuencia finita, los polos no idénticos y la carga de N5. El crecimiento deja la región lineal, limitada por la conducción de los MOS y los rieles. Los transitorios verifican el régimen de gran señal.

Cada recorrido invierte la transición. Dos recorridos devuelven la polaridad inicial y cada etapa aporta una subida y una bajada:

- $t_{pd}=(t_{PLH}+t_{PHL})/2$
- $T_{osc}\approx N(t_{PLH}+t_{PHL})=2Nt_{pd}$
- $f_{osc}\approx 1/(2Nt_{pd})$

Para cargas no uniformes, la primera corrección es $T_{osc}\approx\sum_i(t_{PLH,i}+t_{PHL,i})$. Los cruces dependen de flancos distintos, VTC no lineal, el estado del receptor, acoplamientos de puerta–drenaje y capacitancias entre etapas. Las capacitancias aumentan la carga a transferir y los resistores limitan corriente y degradan los flancos. Con mayor VDD suele aumentar la corriente de conmutación y bajar el retardo, aunque las capacitancias y la excursión también cambian. El proceso desplaza umbrales, movilidad y corriente de los MOS. La temperatura cambia simultáneamente movilidad y umbral, por lo que la dirección neta se obtiene del barrido de este punto de operación.

## Inversor individual

Antes del lazo se ensayó un DUT, su receptor CMOS y un tercer inversor que carga la salida del receptor con una puerta real. La fuente de 0 V VQ mide corriente que entra al receptor sin alterar su tensión. Se integra la corriente entre los cruces 10–90 % de VDRV. La capacitancia efectiva se calcula como $|Q|/(0.8V_{DD})$ y comprende la transición exacta y el acoplamiento del propio receptor. En FO4 se añaden las tres puertas del buffer a VDRV y 10 fF en la salida del buffer. VQ sigue midiendo una puerta receptora. Las entradas iniciales tienen 56 ps medidos entre 10 y 90 %. Para las estimaciones refinadas se ajustó el flanco de entrada a los tiempos de N2 del anillo. La meseta del pulso principal permite medir cruces aislados y la forma de onda del lazo incluye sobremarcha y memoria de la etapa anterior. [Banco](diseno/TB_RETARDOS.sch) · [Medidas FO1 y FO4](20261127T035756447924365Z_principal/pre/inversor.csv)

| Banco | Entrada ↑ (ps) | Entrada ↓ (ps) | tPLH (ps) | tPHL (ps) | tpd (ps) | Salida ↑ (ps) | Salida ↓ (ps) | Cef ↑ (fF) | Cef ↓ (fF) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| INV_FO1_inicial | 56.000 | 56.000 | 39.981 | 23.825 | 31.903 | 52.147 | 22.495 | 1.132 | 0.946 |
| INV_FO1_slew_anillo | 50.603 | 21.951 | 29.298 | 22.880 | 26.089 | 48.162 | 21.121 | 1.135 | 0.943 |
| INV_FO4_slew_anillo | 50.603 | 21.951 | 64.295 | 38.356 | 51.326 | 141.256 | 43.094 | 1.164 | 0.970 |

Con FO1 uniforme resulta **3833.032 MHz**, con error de +24.49 % frente a 3078.926 MHz simulados pre-layout. Cuatro etapas FO1 y una FO4 dan **3211.684 MHz**, con error de +4.31 %. Las dos estimaciones muestran cuánto importa la carga desigual. La suma de retardos medidos dentro del anillo da 324.789 ps pre y 676.652 ps RC, en coherencia con los periodos obtenidos por cruces repetidos del mismo nodo. Estimación (referencia histórica)

## Arranque y oscilación libre

- **A · Constante.** VDD = 1.8 V, punto de operación calculado por Ngspice y simulación transitoria. El banco carece de fuentes de perturbación y de condiciones iniciales impuestas.
- **B · Rampa.** VDD vale 0 hasta 0.1 ns, aumenta linealmente hasta 1.8 V a 2.1 ns y permanece constante.
- **C · Perturbación controlada.** Corriente de 0 a N5. Empieza en cero a 0.100 ns, alcanza ±1 µA a 0.105 ns, mantiene el signo hasta 0.135 ns y vuelve a cero a 0.140 ns. La carga firmada es ±35 aC. Se ensayaron ambas polaridades. En el cierre, la excursión previa del caso C+ fue 0.00000 mV pre y 0.00000 mV RC. El cambio a los primeros 5 ps fue +0.5713 mV pre y +0.3235 mV RC. El caso C− verifica signo inverso en sus medidas. La fuente permanece en 0 A durante la ventana estacionaria.

Las tres modalidades usan punto de operación y prescinden de `.ic`, `.nodeset` y UIC. Se mide como inicio el ascenso de N5 que inaugura cinco ciclos consecutivos con cruces 10–90 % y periodo a ±2 % de su promedio final, tras terminar el evento de arranque. Para A, el tiempo se cuenta desde t = 0. El cálculo puede escapar de un equilibrio inestable por las asimetrías físicas modeladas y el residuo numérico. Un equilibrio preservado por la simetría y la resolución finita también es un resultado posible de la formulación determinista. El arranque en silicio depende de ruido, desajuste y alimentación. [Arranque comparado](20261127T035756447924365Z_principal/arranque_pre_post.svg) · Bancos Xschem ejecutados (referencia histórica)

| Condición | Sostenida pre | Sostenida RC | Inicio pre (ns) | Inicio RC (ns) | Desde fin evento pre (ns) | Desde fin evento RC (ns) |
| --- | --- | --- | --- | --- | --- | --- |
| A · VDD constante | sí | sí | 0.934 | 1.700 | 0.934 | 1.700 |
| B · Rampa de VDD | sí | sí | 2.129 | 2.526 | 0.029 | 0.426 |
| C+ · Pulso positivo | sí | sí | 0.310 | 1.130 | 0.170 | 0.990 |
| C− · Pulso negativo | sí | sí | 0.468 | 0.805 | 0.328 | 0.665 |

## Régimen estacionario y comparación RC

Se simularon 55 ns. Se interpolaron los cruces ascendentes de N5 a VDD/2 después de 33 ns y se promediaron periodos consecutivos completos. El criterio de sostenimiento exige al menos 12 periodos, dispersión y deriva entre ventanas ≤0.5 % y excursiones 10–90 % en todo el lazo. Para el caso nominal los mismos umbrales se aplican a OUT. La desviación de periodos corresponde a la discretización determinista. Jitter físico y ruido de fase quedan fuera de estas medidas. Para retardos se emparejó cada cruce al 50 % del nodo excitador con el cruce opuesto del receptor. IDD es `−I(VVDD)`, la potencia es el promedio de VDD·IDD entre cruces completos, y la energía por ciclo resulta de multiplicarla por el periodo. [N1 a N5 y OUT](20261127T035756447924365Z_principal/etapas_estacionarias.svg) · [Formas de onda e IDD](20261127T035756447924365Z_principal/comparacion_estacionaria.svg) · [Periodos RC individuales](20261127T035756447924365Z_principal/post/C_pos/periodos.csv)

| Magnitud | Unidad | Pre-layout | Post-layout RC | RC − pre |
| --- | --- | --- | --- | --- |
| Frecuencia | MHz | 3078.926 | 1477.865 | -1601.061 |
| Periodo medio | ps | 324.789 | 676.652 | 351.863 |
| Periodo mínimo | ps | 324.782 | 676.647 | 351.866 |
| Periodo máximo | ps | 324.795 | 676.655 | 351.860 |
| Desviación estándar de periodos | ps | 0.004149 | 0.002555 | -0.001594 |
| Ciclos | ciclos | 67 | 31 | -36 |
| Retardo medio del lazo | ps | 32.479 | 67.665 | 35.186 |
| Mínimo OUT | V | -0.040 | -0.024 | 0.016 |
| Máximo OUT | V | 1.743 | 1.828 | 0.085 |
| Excursión OUT | V | 1.783 | 1.852 | 0.069 |
| Ciclo de trabajo OUT | % | 48.181 | 51.332 | 3.152 |
| Subida OUT | ps | 101.797 | 137.268 | 35.471 |
| Bajada OUT | ps | 65.413 | 97.052 | 31.639 |
| Corriente media | µA | 133.825 | 97.842 | -35.983 |
| Potencia media | µW | 240.885 | 176.116 | -64.769 |
| Energía por ciclo | fJ | 78.237 | 119.169 | 40.933 |
| Arranque desde t=0 | ns | 0.310 | 1.130 | 0.820 |
| Arranque desde fin de estímulo | ns | 0.170 | 0.990 | 0.820 |

| Ruta | tPLH pre (ps) | tPHL pre (ps) | tpd pre (ps) | tPLH RC (ps) | tPHL RC (ps) | tpd RC (ps) |
| --- | --- | --- | --- | --- | --- | --- |
| N5 → N1 | 37.899 | 31.776 | 34.838 | 79.354 | 64.869 | 72.112 |
| N1 → N2 | 32.945 | 22.273 | 27.609 | 68.133 | 44.406 | 56.270 |
| N2 → N3 | 29.833 | 22.086 | 25.960 | 61.123 | 44.004 | 52.564 |
| N3 → N4 | 29.660 | 22.155 | 25.907 | 60.642 | 44.039 | 52.341 |
| N4 → N5 | 60.878 | 35.283 | 48.080 | 135.667 | 74.413 | 105.040 |
| N5 → OUT | 68.158 | 51.606 | 59.882 | 98.808 | 81.561 | 90.184 |

El RC redujo la frecuencia en **52.00 %**. Los retardos de cada etapa aumentaron. N5 combina la carga de S1, las tres puertas del buffer, el retorno M3 y los recorridos M2 hacia el buffer. La resistencia en LI, contactos, metal y rieles reduce corriente instantánea, y las capacitancias acopladas cambian las corrientes de los nodos vecinos. Los cambios conjuntos de R y C se traducen en flancos más lentos y en menor frecuencia. La energía por ciclo aumentó a pesar de una potencia media menor. El tiempo extra disponible en cada semiciclo produce mayor máximo en OUT. Las excursiones fuera de los rieles se registran con signo y son coherentes con el acoplamiento dinámico del modelo. [Datos de redes y elementos RC](20261127T035756447924365Z_principal/fisico/cotejo_rc.json)

La siguiente repetición reduce el límite de paso de 2 a 0.5 ps, aprieta `reltol` de 10⁻⁵ a 10⁻⁶ y compara Gear con trapezoidal bajo el mismo paso y tolerancia. Todos los ensayos nominales conservaron la oscilación y la excursión de OUT. Las variaciones absolutas de frecuencia quedaron dentro del criterio de 1 %. El tiempo de arranque calculado sí puede depender de la integración durante el crecimiento inicial. [Cotejo de integración](20261127T035756447924365Z_principal/convergencia.csv)

| Modelo | Ensayo | Referencia | Frecuencia (MHz) | Cambio (%) |
| --- | --- | --- | --- | --- |
| pre | C_fino | C_pos | 3079.752747 | 0.026862 |
| pre | C_tolerancia | C_fino | 3079.769510 | 0.000544 |
| pre | C_gear | C_tolerancia | 3079.608008 | -0.005244 |
| post | C_fino | C_pos | 1477.955593 | 0.006120 |
| post | C_tolerancia | C_fino | 1477.955834 | 0.000016 |
| post | C_gear | C_tolerancia | 1477.938479 | -0.001174 |

## Carga y condiciones de operación

El barrido cambia una variable por vez desde TT, 1.8 V, 27 °C y 10 fF. La frecuencia es la del lazo. El estado de OUT indica si cruza ambos umbrales 10–90 % en la ventana tardía. El buffer aporta aislamiento de la carga externa con acoplamiento residual a N5, observable al cambiar Cext. [Barrido de carga](20261127T035756447924365Z_principal/efecto_carga.svg) · [Resultados pre](20261127T035756447924365Z_principal/pre/resumen.csv) · [Resultados RC](20261127T035756447924365Z_principal/post/resumen.csv)

| Variación individual | Pre MHz | RC MHz | OUT máx pre (V) | OUT máx RC (V) | Estado pre | Estado RC |
| --- | --- | --- | --- | --- | --- | --- |
| OUT · 1 fF | 2979.13 | 1455.12 | 1.885 | 1.849 | OUT 10–90 % | OUT 10–90 % |
| Nominal · 10 fF | 3078.93 | 1477.87 | 1.743 | 1.828 | OUT 10–90 % | OUT 10–90 % |
| OUT · 50 fF | 3087.97 | 1497.22 | 0.650 | 1.036 | OUT limitado | OUT limitado |
| OUT · 100 fF | 3082.01 | 1494.70 | 0.432 | 0.637 | OUT limitado | OUT limitado |
| VDD · 1.65 V | 2611.23 | 1251.28 | 1.607 | 1.680 | OUT 10–90 % | OUT 10–90 % |
| VDD · 1.72 V | 2833.87 | 1358.91 | 1.671 | 1.750 | OUT 10–90 % | OUT 10–90 % |
| VDD · 1.85 V¹ | 3226.50 | 1549.78 | 1.788 | 1.878 | OUT 10–90 % | OUT 10–90 % |
| Temperatura · −20 °C | 3058.68 | 1449.39 | 1.736 | 1.831 | OUT 10–90 % | OUT 10–90 % |
| Temperatura · 85 °C | 3103.45 | 1510.45 | 1.749 | 1.826 | OUT 10–90 % | OUT 10–90 % |
| Proceso · SS | 1976.02 | 957.80 | 1.752 | 1.835 | OUT 10–90 % | OUT 10–90 % |
| Proceso · FF | 4262.58 | 2035.33 | 1.731 | 1.821 | OUT 10–90 % | OUT 10–90 % |

SS produjo la menor frecuencia RC del barrido de proceso, 957.80 MHz, frente a 2035.33 MHz en FF. Las cargas de 50 y 100 fF fueron las condiciones limitantes para observar OUT. Los cinco nodos internos conservaron oscilación bajo esas cargas. Con 100 fF, OUT llegó a 0.637 V post-layout.

¹ Se mantuvo 1.85 V como ensayo de estrés. Aun con VDD dentro de la magnitud de 1.95 V publicada para VGS y VDS de los modelos de 1.8 V, el pre-layout supera 1.95 V en sus picos internos. Los puntos 1.65, 1.72 y 1.8 V caracterizan la dependencia de VDD cerca del nominal. Los máximos, mínimos y tablas de nodos documentan excursiones para cada corrida. El barrido no es una cobertura de todas las combinaciones PVT. [Rangos de validez SPICE publicados por SkyWater](https://skywater-pdk.readthedocs.io/en/main/rules/device-details.html)

## Layout, extracción y cierre físico

Magic coloca ocho instancias de INV con paso de 1.7 µm y el mismo sentido. Un pozo N continuo y los rieles M1 enlazan los taps y las fuentes. M2 conecta etapas vecinas, y M3 retorna N5 a S1 por debajo de las pistas locales a lo largo de 7.36 µm entre centros de vías. Las tres entradas de buffer comparten la extensión M2 de N5, y sus drenadores se unen por M1 a OUT. Las etiquetas físicas de puerto son VDD, GND y OUT. N1 a N5 tienen etiquetas internas y se pueden seguir en la extracción. [Layout jerárquico](20261127T035756447924365Z_principal/fisico/RING5.mag) · [Captura KLayout](20261127T035756447924365Z_principal/fisico/RING5_klayout.png)

El DRC completo `drc(full)` obtuvo cero violaciones en la jerarquía y en su vista aplanada con etiquetas del top. En Magic, `ngspice()` produjo un netlist de dispositivos y otro de RC distribuida con acoplamiento, `extresist simplify on` y umbrales cero. El RC contiene **145 resistores** y **101 capacitores parásitos**. El segmento de mayor resistencia extraída vale 2618.84 Ω. Al contraer solo los resistores se recuperan ocho redes distintas y los MOS con sus terminales D/G/S/B, tamaños, áreas y perímetros exactos. El netlist de dispositivos y el GDSII reimportado se cotejaron de forma independiente con el mismo circuito esperado. Netgen encontró coincidencia única entre `RING5_FLAT` y `RING5`, con puertos equivalentes. El setup reconoce las tres ramas paralelas del buffer. [DRC](20261127T035756447924365Z_principal/fisico/drc.log) · [Dispositivos](20261127T035756447924365Z_principal/fisico/RING5_lvs.spice) · [RC simulado](20261127T035756447924365Z_principal/fisico/RING5_RC.spice) · [LVS original](20261127T035756447924365Z_principal/fisico/RING5_lvs.out) · [LVS reimportado](20261127T035756447924365Z_principal/fisico/reimportado/RING5_gds_lvs.out)

| Par de redes | Suma (fF) |
| --- | --- |
| GND–VDD | 4.38969 |
| GND–N5 | 3.33465 |
| GND–N1 | 0.98878 |
| GND–N4 | 0.97832 |
| GND–N3 | 0.96940 |
| GND–N2 | 0.96726 |
| GND–OUT | 0.87846 |
| N5–VDD | 0.34611 |
| OUT–VDD | 0.27579 |

Las sumas agrupan elementos capacitivos por redes lógicas para situar el acoplamiento. El modelo de simulación conserva los puntos distribuidos de cada conexión.

El GDSII presenta top RING5, una celda hija INV con ocho instancias, ocho canales NMOS y ocho PMOS de 0.42/0.15 µm y ocho taps de cada tipo. La API de KLayout 0.30.14 registró caja `(-0.825,-1.925;12.995,2.25)`, todas las capas y textos de los puertos. SHA-256 `ffc5c21baaae03bb13125a5d03c0b1a408265f76491332d4eeac2b125bc93ebf`. También se verificó lectura mediante KLayout de Windows con `-ne -nc`. La reimportación en un directorio aislado pasó DRC plano y jerárquico, y LVS único. [GDSII](20261127T035756447924365Z_principal/fisico/RING5.gds) · [Inspección y capas](20261127T035756447924365Z_principal/fisico/klayout.json) · [KLayout de Windows](referencias/klayout_windows.log) · [DRC reimportado](20261127T035756447924365Z_principal/fisico/reimportado/magic.log)

## Reproducción y consulta

La reproducción `20261127T035826635884872Z_reproduccion` regeneró esquema, bancos, caracterización FO, los cuatro arranques, extracción RC, verificaciones físicas, GDSII y reimportación. Las tolerancias fijadas antes de cotejar fueron 0.5 % para frecuencia y periodo, 10 mV para extremos y excursión, 2 ps para retardos y flancos, 1 punto porcentual para ciclo de trabajo, 2 % para consumo y 0.25 ns para tiempo observado en B y C. Las comparaciones temporales usan cruces y magnitudes del ciclo. Los GDSII fueron idénticos tras excluir las fechas de BGNLIB y BGNSTR. [Cotejo de registros GDSII](referencias/cotejo_fechas_gds.json) · [Criterios](scripts/criterios.json) · [Cotejo de corridas](cotejo_reproduccion.csv) · Manifiesto de la reproducción (referencia histórica)

El script de consulta reproducible usa una carpeta UTC nueva, coteja hashes de entradas y PDK, conserva comandos, salidas, estados y formas de onda y limita OpenMP a un hilo por proceso. Las corridas principales y los diagnósticos se pueden rastrear en los registros. El visor `circuitos` ofrece la actividad 33 en Circuitos analógicos CMOS. [Reproducción](scripts/reproducir.sh) · [Manifiesto de la revisión](20261127T035756447924365Z_principal/SHA256SUMS.txt) · [Entradas](SHA256_ENTRADAS.txt) · [Manifiesto de entrega](SHA256SUMS.txt) · [Incidencias](INCIDENCIAS.md) · Integración (referencia histórica)
