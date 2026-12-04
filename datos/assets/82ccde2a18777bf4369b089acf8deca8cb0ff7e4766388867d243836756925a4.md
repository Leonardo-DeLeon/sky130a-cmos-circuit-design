# Inversor CMOS como amplificador · Actividad 27

**COMPLETA · Etapa 18 · Revisión `20261126T221216Z_principal`.** El inversor de la actividad 1 opera como amplificador inversor con `Vin,Q = 0.8191 V`, alimentación de 1.8 V y ambos transistores en saturación. En SKY130A TT, a 27 °C y con 10 fF, la ganancia de baja frecuencia es −17.968 V/V pre-layout y −18.007 V/V post-layout RC. La mayor amplitud pico ensayada que cumple el criterio de linealidad en ambos modelos es 20 mV a 1 MHz.

El PDF oficial, página 2, sección IV, actividad 27, pide **«Caracterización en región de operación analógica»** para el **«Inversor como amplificador»**. La sección 1 de la página 1 aplica los ocho pasos a esta actividad. Los puntos de polarización, cargas, frecuencia, tolerancias y amplitudes del informe definen la caracterización de la Etapa 18. [Matriz](MATRIZ.md) · [PDF y procedencia](referencias/PROCEDENCIA.md)

## Circuito y punto de operación

El NMOS descarga la salida y el PMOS la carga. Al subir Vin en la transición aumentan la corriente del NMOS y la descarga neta, mientras cae la corriente del PMOS. La pendiente negativa de la transferencia amplifica e invierte las pequeñas perturbaciones alrededor del punto de operación. En los extremos de Vin, un MOS conduce cerca del régimen triodo mientras el complementario queda en corte. En el centro de la transición ambos conducen, y la corriente de reposo fluye de VDD a GND.

El DUT es el esquemático `inver` de la revisión `etapa2_20261123T222746Z_INV`. Ambos transistores miden W/L = 0.42/0.15 µm, con un dedo y multiplicidad unitaria, y usan `sky130_fd_pr__nfet_01v8` y `sky130_fd_pr__pfet_01v8`. En el esquema, fuente y cuerpo comparten GND en el NMOS y VDD en el PMOS. En la extracción RC, cada terminal alcanza su riel por la resistencia extraída. [Esquemático Xschem](diseno/inver.sch) · [Vista](20261126T221216Z_principal/vistas_xschem/inver.svg) · Cotejo del netlist (referencia histórica)

El banco Xschem añade una fuente ideal de 1.8 V, una fuente de entrada con componentes DC, AC y sinusoidal, y una carga capacitiva a tierra. La inyección de corriente para medir resistencia de salida se añade al banco SPICE en el flujo de caracterización. La alimentación, polarización y carga son externas al DUT y quedan fuera de la celda física `INV`. [Banco Xschem](diseno/TB_INV_AMP.sch) · [Vista](20261126T221216Z_principal/vistas_xschem/TB_INV_AMP.svg) · [Netlist del banco](20261126T221216Z_principal/TB_INV_AMP.spice)

El barrido DC usa 18 001 puntos de 0 a 1.8 V con paso de 0.1 mV. Se diferencia la VTC con diferencias centrales, salvo en los extremos. Se interpola linealmente el cruce Vin = Vout. La polarización común se eligió en la muestra de máxima magnitud de pendiente pre-layout y se mantuvo en el RC. El máximo pre está **12.63 mV por debajo** del cruce y el máximo RC está **12.87 mV por debajo** del suyo. La región útil DC es el tramo contiguo al máximo con ambos MOS en saturación y pendiente de al menos el 90 % de la magnitud máxima de cada modelo. [Curva de transferencia](20261126T221216Z_principal/curva_transferencia.svg) · [Ganancia diferencial](20261126T221216Z_principal/ganancia_diferencial.svg) · [Corriente de alimentación](20261126T221216Z_principal/corriente_dc.svg) · [DC pre](20261126T221216Z_principal/pre/dc.csv) · [DC post](20261126T221216Z_principal/post/dc.csv)

Para clasificar cada MOS se leen los voltajes internos y `Vth` y `Vdsat` de BSIM4. El NMOS cumple $V_{GS}>V_{TH}$ y $V_{DS}>V_{DSAT}$. Para el PMOS se emplean las magnitudes correspondientes a $V_{SG}$ y $V_{SD}$. Los cuatro casos de la tabla cumplen las dos desigualdades. Cada corriente de drenador es de unos 6.57 µA pre y 6.37 µA post. OP pre (referencia histórica) · OP post (referencia histórica)

| Dispositivo y modelo | Magn. de Vgs (V) | Magn. de Vth (V) | Magn. de Vds (V) | Magn. de Vdsat (V) | gm (µS) | gds (µS) | Región |
|---|---:|---:|---:|---:|---:|---:|---|
| NMOS pre | 0.819095 | 0.774440 | 1.057014 | 0.091398 | 75.104 | 3.752 | Saturación |
| PMOS pre | 0.980895 | 0.693620 | 0.742968 | 0.288477 | 40.313 | 2.672 | Saturación |
| NMOS post | 0.817578 | 0.774773 | 1.041662 | 0.090627 | 73.577 | 3.691 | Saturación |
| PMOS post | 0.976561 | 0.694423 | 0.746421 | 0.284680 | 39.718 | 2.605 | Saturación |

La transconductancia $g_m$ da el cambio de corriente frente a la tensión de puerta y la conductancia $g_{ds}$ frente a la tensión de drenador, con las otras tensiones del dispositivo fijas. Con rieles a tierra AC, las transconductancias de ambos MOS se suman y las conductancias de drenador cargan en paralelo la salida. El modelo de primer orden da $A_v = -(g_{mn}+g_{mp})/(g_{dsn}+g_{dsp})$ y $R_{out} = 1/(g_{dsn}+g_{dsp})$. La estimación de ganancia difiere en magnitud del resultado DC en +0.0013 % pre y −0.0732 % post. La aproximación de resistencia post es 4.45 kΩ inferior a la obtenida en el puerto, que incluye las ramas resistivas y la realimentación por degeneración en las fuentes. La corriente de reposo se calcula como `−I(VVDD)` y el consumo de potencia como $V_{DD}I_{DD}$.

| Parámetro nominal | Pre-layout | Post-layout RC | Diferencia post − pre |
|---|---:|---:|---:|
| Vin de polarización (V) | 0.8191 | 0.8191 | 0 |
| Vout de polarización (V) | 1.057023 | 1.044814 | −0.012209 |
| Vin de máxima ganancia (V) | 0.8191 | 0.8182 | −0.0009 |
| Vin = Vout (V) | 0.831729 | 0.831067 | −0.000662 |
| Ganancia diferencial máxima (V/V) | −17.96810 | −18.00933 | −0.04124 |
| Ganancia DC en la polarización común (V/V) | −17.96810 | −18.00703 | −0.03894 |
| Ganancia estimada por gm/gds (V/V) | −17.96834 | −17.99386 | −0.02552 |
| Ganancia AC a 1 kHz (V/V) | −17.96810 | −18.00704 | −0.03894 |
| Magnitud AC a 1 kHz (dB) | 25.0900 | 25.1088 | +0.0188 |
| Resistencia de salida a 1 kHz (kΩ) | 155.688 | 163.268 | +7.579 |
| Ancho de banda a −3 dB, 10 fF (MHz) | 96.657 | 90.470 | −6.187 |
| Corriente de reposo (µA) | 6.56616 | 6.37286 | −0.19329 |
| Potencia de reposo (µW) | 11.8191 | 11.4712 | −0.3479 |
| Región útil DC (V) | 0.8005 a 0.8499 | 0.8000 a 0.8487 | −0.5 / −1.2 mV en los extremos |
| THD a 1 mV pico (%) | 0.00144 | 0.00727 | +0.00584 puntos porcentuales |
| THD a 50 mV pico (%) | 10.89081 | 10.62787 | −0.26294 puntos porcentuales |
| Mayor amplitud lineal ensayada (mV pico) | 20 | 21 | +1 |

[Tabla de medidas con precisión completa](20261126T221216Z_principal/comparacion_analogica.csv)

## Respuesta AC y efecto de la carga

Se linealiza alrededor de Q con `AC 1` y se calcula $H(f)=V_{out}(f)/V_{in}(f)$. El 1 V de la fuente AC normaliza el cociente del modelo linealizado. La amplitud física del seno en transitorio se ajusta en milivoltios con un parámetro independiente. Se usaron 100 puntos por década de 1 kHz a 100 GHz para registrar la meseta de baja frecuencia, el primer cruce de −3 dB relativo a esa meseta y la evolución posterior de magnitud y fase. La banda de paso parte de DC y su ancho corresponde a ese primer cruce, interpolado en $\log_{10}(f)$. El extremo superior permite ver la respuesta simulada lejos del corte y queda fuera de la banda útil.

| Carga | Corte pre (MHz) | Corte post RC (MHz) | Cambio |
|---|---:|---:|---:|
| 10 fF | 96.657 | 90.470 | −6.40 % |
| 50 fF | 20.173 | 19.162 | −5.01 % |
| 100 fF | 10.142 | 9.652 | −4.83 % |

Para medir $R_{out}$ se mantiene el sesgo, se fija la excitación AC de entrada a cero y se inyecta una corriente AC de 1 µA desde tierra hacia la salida, con componente DC cero. Se toma $\operatorname{Re}(V_{out}/I_{iny})$ a 1 kHz, muy por debajo del corte con 10 fF. La fase de la transferencia es casi +180° a 1 kHz y cae con la frecuencia. Con 10 fF a 1 MHz es 179.408° pre y 179.367° post. [Bode de magnitud](20261126T221216Z_principal/bode_magnitud.svg) · [Bode de fase](20261126T221216Z_principal/bode_fase.svg) · [Comparación de cargas](20261126T221216Z_principal/comparacion_cargas.csv) · Ganancia pre (referencia histórica) · Ganancia post (referencia histórica) · Z de salida pre (referencia histórica) · Z de salida post (referencia histórica)

## Transitorio y límite de amplitud

Se aplica un seno de 1 MHz sobre Q con 10 fF. Esa frecuencia queda unas 90 veces por debajo del menor corte de ambos modelos con la carga nominal. Se simulan 8 µs con paso máximo de 1 ns y se analizan cuatro períodos completos entre 3 y 7 µs, en una malla uniforme de 1 ns. La ganancia y la fase salen del cociente entre fundamentales complejas. La THD es la raíz de la suma de cuadrados de los armónicos 2–10 dividida por la amplitud fundamental.

El criterio operativo exige THD ≤ 1 %, error de magnitud ≤ 2 % y error de fase ≤ 1° respecto a AC a 1 MHz, con salida al menos a 10 mV de los rieles. Se ensayaron 20 amplitudes de 0.25 a 50 mV pico, con muestras adicionales cerca del límite. A 1 mV se obtuvieron 17.966 V/V y 179.408° pre, y 18.005 V/V y 179.367° post. En ambos casos la salida está lejos de los rieles y coincide con AC dentro de 0.005 % en magnitud. A 50 mV aparecen ganancia comprimida y distorsión visible por la curvatura de la VTC. El margen a ambos rieles todavía supera 0.15 V.

| Entrada (mV pico) | Ganancia pre (V/V) | Ganancia post (V/V) | THD pre (%) | THD post (%) | Lineal pre / post |
|---:|---:|---:|---:|---:|---|
| 1 | 17.9664 | 18.0052 | 0.0014 | 0.0073 | Sí / sí |
| 5 | 17.9488 | 17.9880 | 0.0349 | 0.0454 | Sí / sí |
| 10 | 17.8924 | 17.9330 | 0.1488 | 0.1407 | Sí / sí |
| 20 | 17.6391 | 17.6863 | 0.7947 | 0.7022 | Sí / sí |
| 21 | 17.5992 | 17.6476 | 0.9186 | 0.8134 | Fuera / sí |
| 22 | 17.5554 | 17.6051 | 1.0622 | 0.9431 | Fuera / fuera |
| 50 | 14.9262 | 14.9707 | 10.8908 | 10.6279 | Fuera / fuera |

En ambos modelos la compresión determina la primera amplitud fuera de criterio. El máximo lineal queda acotado por 20–21 mV pico pre y 21–22 mV pico post. La entrada puede superar levemente el borde del criterio de pendiente instantánea DC y seguir cumpliendo el criterio transitorio sobre cuatro períodos. Para permanecer toda la excursión dentro de la región DC de ambos modelos a la polarización común, el máximo simétrico según la malla es 18.6 mV pico. [Formas de onda](20261126T221216Z_principal/transitorios.svg) · [Distorsión](20261126T221216Z_principal/distorsion.svg) · [Comparación de amplitudes](20261126T221216Z_principal/comparacion_transitorio.csv) · [Medidas pre](20261126T221216Z_principal/pre/transitorio_medidas.csv) · [Medidas post](20261126T221216Z_principal/post/transitorio_medidas.csv)

## Verificación física y parásitos

Magic procesó una copia aislada de `INV.mag` con identidad SHA-256 respecto de la actividad 1. La celda única pasó `drc(full)` con cero violaciones. Netgen comparó `INV` de Magic con `inver` de Xschem y registró coincidencia única, con dos dispositivos, cuatro redes y puertos equivalentes. Se comprobó además la topología de la red RC al reducir sus resistores y cotejar para cada transistor sus terminales D/G/S/B con los de la extracción de dispositivos. [Layout](20261126T221216Z_principal/fisico/INV.mag) · [DRC y extracción](20261126T221216Z_principal/fisico/magic.log) · [Netlist de dispositivos](20261126T221216Z_principal/fisico/INV_lvs.spice) · [LVS](20261126T221216Z_principal/fisico/INV_lvs.out) · [Cotejo RC](20261126T221216Z_principal/fisico/conectividad_rc.json)

Magic usó el estilo `ngspice()`, capacitancia a sustrato y acoplamiento activos, `extresist` simplificado y umbrales de resistencia y capacitancia en cero. El resultado tiene 9 resistores y 11 capacitores explícitos. Las ramificaciones resistivas de VDD y GND cambian las tensiones en los terminales de fuente y cuerpo. En Q cae la corriente un 2.94 % y baja Vout 12.21 mV. A baja frecuencia sube $R_{out}$ un 4.87 %, mientras la magnitud de ganancia cambia solo un 0.22 %. El polo dominante se desplaza a menor frecuencia por el aumento de resistencia de salida y la carga parasitaria adicional. Por ejemplo, el RC añade acoplamiento directo de 0.01428 fF entre entrada y salida y capacitancias distribuidas a GND. El efecto relativo sobre ancho de banda disminuye al subir la carga externa. Las caídas resistivas cambian también la curvatura local. La THD post queda por encima de pre a 1 mV y por debajo a 20 y 50 mV. [Extracción RC](20261126T221216Z_principal/fisico/INV_RC.spice) · [Configuración Magic](scripts/fisico.tcl)

Se inspeccionó con KLayout el **mismo GDSII** entregado en la actividad 1, SHA-256 `ac26104add3b0a70f3173914a02dd7b4cbf833caddad868669c9c75850928196`. Tiene top `INV`, una celda, 15 pares capa/datatype, caja de 1.735 × 3.000 µm, DBU de 0.001 µm y las cuatro etiquetas previstas. También se reimportó en un directorio aislado y pasó DRC completo y LVS independiente. GDSII (referencia histórica) · [KLayout](20261126T221216Z_principal/fisico/klayout.log) · [Captura](20261126T221216Z_principal/fisico/INV_klayout.png) · [DRC reimportado](20261126T221216Z_principal/fisico/gds_reimportado/magic.log) · [LVS reimportado](20261126T221216Z_principal/fisico/gds_reimportado/INV_gds_lvs.out)

## Reproducción y alcance

La corrida independiente `20261126T221336Z_reproduccion` regeneró los netlists de Xschem, las 36 002 muestras DC combinadas, los seis barridos AC, las pruebas de impedancia y los 40 transitorios, además del DRC, las extracciones y ambos LVS. El cotejo encontró las 15 tablas y los dos resúmenes numéricos idénticos y confirmó coincidencia de los archivos de referencia y físicos. Los bancos y logs conservan los comandos y códigos de salida. El script escribe en un directorio fechado nuevo y comprueba las huellas de entrada y de 170 archivos del PDK asociados a TT. [Cotejo](cotejo_reproduccion.json) · [Script](scripts/reproducir.sh) · [Entradas SHA-256](SHA256_ENTRADAS.txt) · [Manifiesto de entrega](SHA256SUMS.txt) · [Incidencias](INCIDENCIAS.md) · Integración en circuitos (referencia histórica)

Los resultados caracterizan un único punto PVT nominal y una excitación y carga ideales. La aplicación final puede cambiar la polarización, el ancho de banda y el intervalo lineal con la esquina, la tensión, la temperatura, la impedancia de la fuente y la carga real.
