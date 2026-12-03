# Amplificador CMOS de fuente común · Actividad 28

**COMPLETA · Etapa 19 · Revisión `20261127T010238Z_principal`.** La revisión oficial es `CS_TRIODE_LOAD`, con NMOS amplificador y PMOS de carga conectados en la misma celda. A SKY130A TT, 1.8 V, 27 °C y 10 fF, la ganancia de baja frecuencia fue de −6.809 V/V pre-layout y −7.071 V/V post-layout RC. El núcleo `CS_AMP` con 20 kΩ ideales externos también se caracterizó y verificó físicamente. [Auditoría](AUDITORIA.md) · [Matriz](MATRIZ.md)

## Arquitectura

Un aumento de VIN incrementa la corriente de drenador del NMOS. Parte de la caída en la carga se traduce en una disminución de VOUT. Alrededor del punto de reposo el NMOS convierte voltaje en corriente con la transconductancia $g_m$, y $g_{ds}$ representa el cambio incremental de corriente por voltaje de drenador a las otras tensiones constantes. La pendiente de la transferencia es negativa.

- `CS_TRIODE_LOAD` incluye M1 NMOS de 10/1 µm y M2 PMOS de 2.350/1 µm, con un dedo y `nf = mult = m = 1` efectivos. Los drenadores comparten VOUT. En el esquema conectan fuente y cuerpo del NMOS a GND y fuente y cuerpo del PMOS a VDD. La fuente externa VLOAD fija la puerta de M2 a 0 V nominal y la mantiene fija en AC. El banco aporta Vin, VDD y la carga capacitiva. [Esquemático](diseno/CS_TRIODE_LOAD.sch) · [Símbolo](diseno/CS_TRIODE_LOAD.sym) · [Banco](diseno/CS_TRIODE_LOAD_TEST.sch)
- `CS_AMP` conserva un NMOS de 10/1 µm con un dedo y sus tres puertos VIN, VOUT y GND. El banco añade la resistencia ideal de 20 kΩ desde VDD a VOUT, junto con las fuentes y la carga capacitiva. El área física y LVS corresponden al núcleo NMOS. [Esquemático](diseno/CS_AMP.sch) · [Símbolo](diseno/CS_AMP.sym) · [Banco](diseno/CS_AMP_TEST.sch)

Con la fuente y el cuerpo a tierra AC y la entrada de polarización de la carga fija, la ecuación incremental es `gm_n·vin + (gds_n + g_carga)·vout = 0`. Por eso $A_v \approx -g_{mn}/(g_{dsn}+g_\mathrm{carga})$ y $R_\mathrm{out} \approx 1/(g_{dsn}+g_\mathrm{carga})$. En CS_AMP, `g_carga = 1/20 kΩ`. Para CS_TRIODE_LOAD en triodo, `g_carga = gds_p`. A Q pre-layout esta última equivale a 16.68 kΩ incrementales, mientras la razón estática VSD/ID vale 10.50 kΩ. En la extracción, las caídas en fuente, cuerpo y drenador modifican la respuesta en el puerto. La corriente estática se obtiene como `−I(VVDD)` y la potencia como `VDD·IDD`.

## Polarización y regiones de operación

Se barrió VIN de 0 a 1.8 V en 9 001 puntos con 0.2 mV de paso. Se comprobaron la tensión de barrido y el VIN real contra el valor solicitado en cada muestra. Para derivar la ganancia se usaron diferencias centrales, con diferencias unilaterales en los extremos. Cada punto registra `gm`, `gds`, `gmbs`, `Vgs`, `Vds`, `Vbs`, `Vth`, `Vdsat` e ID de BSIM4, además de VOUT e IDD. [DC integrado pre](20261127T010238Z_principal/CS_TRIODE_LOAD/pre/dc.csv) · [DC integrado post](20261127T010238Z_principal/CS_TRIODE_LOAD/post/dc.csv) · [DC con RD pre](20261127T010238Z_principal/CS_AMP/pre/dc.csv) · [DC con RD post](20261127T010238Z_principal/CS_AMP/post/dc.csv)

El intervalo útil DC requiere magnitud de pendiente mayor que 1 V/V, salida a más de 100 mV de ambos rieles según la malla, sobreumbral de al menos 20 mV y un margen de saturación del NMOS de al menos 30 mV. En la variante integrada también se exige margen de triodo de al menos 30 mV al PMOS. Se usan magnitudes de tensión para el PMOS. Se clasifica saturación cuando `|Vds| ≥ |Vdsat|`, y triodo cuando `|Vds| < |Vdsat|`, con ambos dispositivos por encima de su umbral interno según `|Vgs|−|Vth|`. Los márgenes de 30 mV son criterios de esta etapa.

Se exploró VLOAD en 0, 0.15, 0.30, 0.45 y 0.60 V. Las excursiones útiles pre-layout obtenidas fueron, respectivamente, 0.575, 0.432, 0.304, 0.197 Vpp y un intervalo vacío bajo los criterios. La puerta del PMOS a 0 V proporciona la mayor excursión de los sesgos ensayados. Para cada variante se escogió VIN donde VOUT queda más cerca del punto medio de su intervalo útil, lo que reparte el margen de salida. Después se verificó la linealidad en transitorio. En la variante integrada, la pendiente global llega a unos −88 V/V con el PMOS en saturación, fuera del intervalo útil y el antiguo sesgo de 0.754788 V cae cerca del borde inferior de VOUT. Una estimación local del segundo armónico a 1 mV pico, calculada como `|Vout″|·A/(4·|Vout′|)` a partir de la VTC pre-layout, da 0.64 % al centro frente a 2.65 % cerca del sesgo histórico. La medida transitoria en el centro confirma 0.64 %. [Barrido de VLOAD y regiones](20261127T010238Z_principal/CS_TRIODE_LOAD/barrido_vload.svg) · [Tabla de polarización](20261127T010238Z_principal/CS_TRIODE_LOAD/pre/barrido_vload.csv)

| MOS en Q | Magn. Vgs (V) | Magn. Vth (V) | Magn. Vds (V) | Magn. Vdsat (V) | gm (µS) | gds (µS) | Región |
|---|---:|---:|---:|---:|---:|---:|---|
| Integrado NMOS pre | 0.73420 | 0.57662 | 1.41202 | 0.15270 | 420.69 | 1.810 | Saturación |
| Integrado NMOS post | 0.73375 | 0.57674 | 1.39871 | 0.15230 | 418.98 | 1.808 | Saturación |
| Integrado PMOS pre | 1.80000 | 0.99498 | 0.38797 | 0.70737 | 57.17 | 59.966 | Triodo |
| Integrado PMOS post | 1.79485 | 0.99632 | 0.39008 | 0.70219 | 57.58 | 58.618 | Triodo |
| RD externa NMOS pre | 0.74620 | 0.57662 | 0.97466 | 0.16141 | 445.53 | 2.320 | Saturación |
| RD externa NMOS post | 0.74569 | 0.57676 | 0.97903 | 0.16096 | 443.98 | 2.302 | Saturación |

En el intervalo útil integrado se comprobaron todos los puntos. El menor margen de triodo de M2 fue de unos 32.4 mV pre y 34.4 mV post, y el menor margen de saturación de M1 fue de unos 0.955 V pre y 0.951 V post. Se conservaron las diferencias de `Vgs−Vth` y `Vds−Vdsat` por punto. [Transferencia integrada](20261127T010238Z_principal/CS_TRIODE_LOAD/curva_transferencia.svg) · [Ganancia diferencial y corriente integrada](20261127T010238Z_principal/CS_TRIODE_LOAD/ganancia_corriente_dc.svg) · [Transferencia con RD](20261127T010238Z_principal/CS_AMP/curva_transferencia.svg) · [Ganancia diferencial y corriente con RD](20261127T010238Z_principal/CS_AMP/ganancia_corriente_dc.svg)

## Comparación pre-layout y post-layout

En cada top se mantuvieron VIN de reposo, VLOAD, 1.8 V, 27 °C, modelos TT, carga y estímulos. Se comparó también una repolarización post al nuevo centro del intervalo útil. El máximo de pendiente dentro del intervalo y el máximo global se informan por separado.

| Parámetro | CS_TRIODE_LOAD pre | CS_TRIODE_LOAD post RC | CS_AMP pre | CS_AMP post RC |
|---|---:|---:|---:|---:|
| VIN común de reposo (V) | 0.7342 | 0.7342 | 0.7462 | 0.7462 |
| VOUT de reposo (V) | 1.4120 | 1.3996 | 0.9747 | 0.9800 |
| IDD (µA) | 36.956 | 36.698 | 41.267 | 41.000 |
| Potencia de VDD (µW) | 66.521 | 66.056 | 74.280 | 73.800 |
| Ganancia diferencial en Q (V/V) | −6.810 | −7.071 | −8.515 | −8.434 |
| Ganancia estimada gm/gds (V/V) | −6.810 | −6.934 | −8.516 | −8.489 |
| Ganancia AC a 1 kHz (V/V) | −6.809 | −7.071 | −8.515 | −8.434 |
| Magnitud a 1 kHz (dB) | 16.662 | 16.990 | 18.604 | 18.520 |
| Rout a 1 kHz (kΩ) | 16.186 | 16.985 | 19.113 | 19.125 |
| Ancho de banda a 10 fF (MHz) | 441.76 | 323.65 | 501.56 | 375.32 |
| VIN útil DC (V) | 0.6532–0.7582 | 0.6514–0.7570 | 0.6044–0.8264 | 0.6046–0.8274 |
| VOUT útil DC (V) | 1.1250–1.7000 | 1.1205–1.6999 | 0.2502–1.7000 | 0.2521–1.6997 |
| VIN en pico global de ganancia (V) | 0.7650 | 0.7636 | 0.7930 | 0.7940 |
| VIN en máximo útil de ganancia (V) | 0.7582 | 0.7570 | 0.7930 | 0.7940 |

En la variante integrada, la pendiente y AC concuerdan dentro de 0.002 % en Q. La estimación por gm y gds difiere del valor AC post en torno al 1.9 %. La repolarización post a 0.7326 V centra la excursión, da VOUT ≈ 1.4106 V y produce una magnitud de ganancia de 6.786 V/V. En CS_AMP, el centro post queda a 0.7466 V, con VOUT ≈ 0.9766 V y ganancia de −8.450 V/V. Se conservaron las mediciones principales a los sesgos comunes de la tabla. [Comparación integrada y diferencias](20261127T010238Z_principal/CS_TRIODE_LOAD/comparacion_analogica.csv) · [Repolarización integrada](20261127T010238Z_principal/CS_TRIODE_LOAD/post/repolarizacion.json) · [Comparación con RD y diferencias](20261127T010238Z_principal/CS_AMP/comparacion_analogica.csv) · [Repolarización con RD](20261127T010238Z_principal/CS_AMP/post/repolarizacion.json)

## AC y efecto de la carga

Se aplicó `AC 1` para normalizar el cociente VOUT/VIN en el modelo linealizado. Las magnitudes de baja frecuencia se midieron a 1 kHz. El barrido de 100 puntos por década entre 1 kHz y 100 GHz contiene la meseta y el primer cruce 3 dB por debajo de ella, interpolado en frecuencia logarítmica, y cubre suficientes décadas por encima de los cortes. El ancho de banda es el primer cruce de la etapa pasa-bajos. Para Rout se mantuvo el punto DC, se fijó Vin AC en cero y se inyectó 1 µA AC en VOUT desde GND. Se registró la parte real de VOUT/I a 1 kHz.

| Capacitancia externa | Integrado pre (MHz) | Integrado post (MHz) | RD externa pre (MHz) | RD externa post (MHz) |
|---:|---:|---:|---:|---:|
| 10 fF | 441.76 | 323.65 | 501.56 | 375.32 |
| 50 fF | 157.05 | 135.64 | 146.24 | 133.60 |
| 100 fF | 87.18 | 78.60 | 77.74 | 74.03 |

Las cargas externas aumentan la capacitancia vista en la salida y reducen el ancho de banda de los dos circuitos. Con 10 fF la extracción reduce el ancho de banda en 26.7 % para la etapa integrada y en 25.2 % para el núcleo con RD. El efecto porcentual disminuye al agregar carga externa. Las capacitancias de difusión y de acoplamiento aumentan la carga, mientras que resistencias de contacto, difusión, conexiones de cuerpo y ruteo cambian las tensiones terminales y la resistencia de salida efectiva. En la etapa integrada, por ejemplo, aparece acoplamiento de aproximadamente 0.53 fF entre VIN y VOUT, parasitaje a GND en la red de salida y caídas resistivas en el camino de VDD a la fuente del PMOS. La salida DC cae 12.5 mV y Rout sube cerca del 4.9 %. El modelo extraído incluye las áreas y perímetros reales de las difusiones en lugar de sus estimaciones esquemáticas, así como C y R explícitas. [Bode integrado, magnitud](20261127T010238Z_principal/CS_TRIODE_LOAD/bode_magnitud.svg) · [Bode integrado, fase](20261127T010238Z_principal/CS_TRIODE_LOAD/bode_fase.svg) · [Bode con RD, magnitud](20261127T010238Z_principal/CS_AMP/bode_magnitud.svg) · [Bode con RD, fase](20261127T010238Z_principal/CS_AMP/bode_fase.svg)

## Transitorio, distorsión y excursión

El seno de 1 MHz queda más de 300 veces por debajo del menor corte a 10 fF. Se simularon 8 µs y se analizaron cuatro ciclos completos entre 3 y 7 µs con paso de 1 ns. El cociente de las fundamentales complejas da ganancia y fase. La THD es el valor cuadrático combinado de los armónicos del 2 al 10 referido a la fundamental. Se conservaron los criterios de la Etapa 18 de THD ≤ 1 %, error de magnitud ≤ 2 % y error de fase ≤ 1° respecto a AC a 1 MHz. La clasificación conjunta también exige que la excursión de VIN quede en su intervalo útil DC y que la salida permanezca a 10 mV o más de los rieles.

| Medida a 1 MHz y 10 fF | Integrado pre | Integrado post | RD externa pre | RD externa post |
|---|---:|---:|---:|---:|
| Ganancia fundamental a 1 mV pico (V/V) | 6.8107 | 7.0723 | 8.5154 | 8.4337 |
| Fase a 1 mV pico (°) | 179.851 | 179.797 | 179.867 | 179.822 |
| THD a 1 mV pico (%) | 0.640 | 0.660 | 0.124 | 0.124 |
| Mayor entrada conforme ensayada (mV pico) | 1 | 1 | 8 | 8 |
| Primera entrada fuera de criterio (mV pico) | 2 | 2 | 9 | 9 |
| Excursión de salida a la mayor entrada conforme (mVpp) | 13.62 | 14.15 | 136.19 | 134.88 |
| THD a 50 mV pico (%) | 44.22 | 42.59 | 6.00 | 5.98 |

Las fases próximas a 180° confirman inversión. A 1 mV el mayor error de magnitud frente a AC queda por debajo del 0.02 %. El segundo armónico domina el inicio de la distorsión. En la etapa integrada la ganancia fundamental aumenta al crecer la amplitud y la forma de onda llega a la zona de mayor pendiente a 50 mV y su mínimo de salida está por debajo del borde de triodo medido en DC. En CS_AMP se observa compresión de alrededor de 1.3 % a 50 mV, con THD cercana a 6 %. El primer fallo de las dos variantes se debe al umbral de THD. Los límites de amplitud están acotados por la malla ensayada y corresponden a TT, 27 °C, 1.8 V, 1 MHz, 10 fF y los puntos Q indicados. [Ondas integradas](20261127T010238Z_principal/CS_TRIODE_LOAD/transitorios.svg) · [Distorsión integrada](20261127T010238Z_principal/CS_TRIODE_LOAD/distorsion.svg) · [Ondas con RD](20261127T010238Z_principal/CS_AMP/transitorios.svg) · [Distorsión con RD](20261127T010238Z_principal/CS_AMP/distorsion.svg)

## Layout, extracción y reproducción

Los dos layouts usan el mismo dibujo de NMOS de 10/1 µm, con filas de contactos sobre las difusiones y un tap de sustrato unido a la alimentación correspondiente. La celda integrada añade el PMOS de 2.350/1 µm dentro de su nwell, su tap a VDD y el ruteo de VOUT en metal1. Los puertos VIN, VOUT, GND, VDD y VLOAD acceden al top integrado. El núcleo con RD expone solo VIN, VOUT y GND. [Generación Magic](scripts/layout.tcl) · [Layout integrado](20261127T010238Z_principal/CS_TRIODE_LOAD/fisico/CS_TRIODE_LOAD.mag) · [Layout del núcleo](20261127T010238Z_principal/CS_AMP/fisico/CS_AMP.mag)

Ambos pasaron `drc(full)` con cero violaciones y LVS con coincidencia única en Magic y en los GDSII reimportados. En la corrida principal se inspeccionaron los GDSII con KLayout 0.30.12 en modo visor. Se comprobaron top, una celda por archivo, capas, puertos y huellas. La extracción `ngspice()` tuvo capacitancia y acoplamiento activos y resistencia distribuida con `extresist` y umbrales cero. La etapa integrada produjo 219 R y 54 C. El núcleo produjo 141 R y 5 C en la corrida principal. Al reducir exclusivamente las redes de R, en ambos casos coincidieron los dispositivos, sus dimensiones, D/G/S/B y los puertos con el esquema. [Cotejo RC integrado](20261127T010238Z_principal/CS_TRIODE_LOAD/fisico/conectividad_rc.json) · [Cotejo RC del núcleo](20261127T010238Z_principal/CS_AMP/fisico/conectividad_rc.json) · [Matriz física y eléctrica](MATRIZ.md)

La reproducción independiente `20261127T010238Z_reproduccion` recreó los dos esquemas netlistados, DC, AC, transitorios, layouts, extracciones, GDSII y LVS. Las 37 tablas fueron conformes, con igualdad exacta en pre-layout. La topología reducida de RC siguió siendo equivalente pese a que Magic cambió la segmentación resistiva a 217 R para la etapa integrada y 142 R para el núcleo. La máxima diferencia de VOUT DC fue 0.66 µV, la de pendiente 0.000084 V/V y la de THD 0.000020 puntos porcentuales. El margen de comparación se fijó en 10 µV, 0.001 V/V y 0.001 puntos porcentuales, respectivamente. Los archivos Magic coincidieron al omitir la fecha. Para el GDSII integrado coincidió el archivo completo, y para CS_AMP coincidieron todos los registros salvo las fechas de cabecera de librería y celda. La huella SHA-256 se conserva para cada archivo concreto. KLayout confirmó de nuevo los tops, capas y etiquetas de ambos GDSII regenerados. KLayout reproducido CS_AMP (referencia histórica) · KLayout reproducido CS_TRIODE_LOAD (referencia histórica) · [Cotejo de reproducción](cotejo_reproduccion.json) · [Incidencias](INCIDENCIAS.md) · [Procedencia](referencias/PROCEDENCIA.md) · [Manifiesto SHA-256](SHA256SUMS.txt) · Integración en circuitos (referencia histórica)
