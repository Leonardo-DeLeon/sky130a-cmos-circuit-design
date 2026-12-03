# SKY130A · Operacional CMOS de dos etapas

**COMPLETA · actividad 32 · revisión `20261127T032118198076986Z_principal` · top `OPAMP_2STAGE`.** A TT, 1.8 V, 27 °C y 100 fF externos, el modelo RC da **79.879 dB** de ganancia diferencial, **10.964 MHz** de cruce de lazo y **69.092°** de margen de fase. Entrega seguimiento unitario de 0.870 a 1.315 V con todos los transistores en saturación BSIM4. El consumo nominal, incluida IREF, es **75.50 µW**. Criterios (referencia histórica) · [Matriz](MATRIZ.md) · Datos pre/post (referencia histórica)

El PDF oficial pide «Diseño de dos etapas» en la fila 32, página 2. Los ocho pasos figuran en la página 1. Las metas eléctricas y tolerancias de reproducción se fijaron para esta entrega. La ventana útil que se informa usa un error máximo de seguimiento de 5 mV y margen de saturación BSIM4 positivo en todos los MOS. [Auditoría de una etapa](<../../../Etapa22_20261127T030801Z_Act32_OPAMP_2STAGE/AUDITORIA_1_ETAPA.md>)

## Arquitectura y polarización

M1 y M2 forman el diferencial NMOS y M3 y M4 son el espejo PMOS 1:1. Cuando VINP aumenta, M2 extrae más corriente del nodo N1 y M1 programa menos corriente en la carga. N1 disminuye. M7, PMOS de fuente común, invierte este cambio y eleva VOUT. M8 es la carga activa NMOS. El nodo N1 de 0.644 V deja a M7 un `VSG` BSIM de 1.155 V y un margen de saturación de 620 mV. La vista de la primera etapa local comparte los mismos terminales y dimensiones de M1–M6. Esquemático completo (referencia histórica) · Primera etapa adaptada (referencia histórica) · Símbolo (referencia histórica)

IREF suministra 4 µA desde VDD a la rama de M6. La referencia de corriente es externa. Su tensión se convierte en el sesgo de los sumideros integrados M5 y M8 mediante el diodo NMOS M6. A la salida de reposo VREF vale 0.742 V, TAIL 0.302 V, NX 0.686 V, N1 0.644 V y VOUT 1.02944 V con VINP = 1.03 V. Las razones geométricas de M5 y M8 respecto de M6 son 2:1 y 6:1. El modelo da 8.336 µA de cola, 4.165 µA por M1 y 4.171 µA por M2, y 29.608 µA en M7 y M8. Las relaciones de corriente difieren de las geométricas por efectos de VDS, ancho, polarización y el RC. No se aplica la polarización PMOS fija de la actividad 31. El caso nominal BSIM4 tiene un margen mínimo de 131.1 mV en M5. Los valores del modelo reportan `gm`, `gmbs`, `gds`, `Vth`, `Vdsat`, `Vgs` y `Vds`. Tabla BSIM4 pre (referencia histórica) · Tabla BSIM4 RC (referencia histórica)

| Dispositivo | Modelo | W/L por unidad (µm) | Unidades | D / G / S / B |
|---|---|---:|---:|---|
| M1A/B | NMOS 1.8 V | 2/1 | 2 | NX / VINN / TAIL / GND |
| M2A/B | NMOS 1.8 V | 2/1 | 2 | N1 / VINP / TAIL / GND |
| M3A/B | PMOS 1.8 V | 3/1 | 2 | NX / NX / VDD / VDD |
| M4A/B | PMOS 1.8 V | 3/1 | 2 | N1 / NX / VDD / VDD |
| M5 | NMOS 1.8 V | 4/2 | 1 | TAIL / IREF / GND / GND |
| M6 | NMOS 1.8 V | 2/2 | 1 | IREF / IREF / GND / GND |
| M7 | PMOS 1.8 V | 36/1 | 1 | VOUT / N1 / VDD / VDD |
| M8 | NMOS 1.8 V | 12/2 | 1 | VOUT / IREF / GND / GND |

Cada unidad tiene `nf=1` y multiplicidad 1. El capacitor `sky130_fd_pr__cap_mim_m3_1` de 22 × 22 µm conecta la placa superior a N1 y la inferior M3 a VOUT. Su capacitancia efectiva de pequeña señal, medida con (C=-Im I(Vcap)/(2π f)) a 1 Hz, es 982.502 fF en TT. Su modelo PDK incluye resistencia serie. La placa inferior se conecta a la salida, el nodo de menor resistencia incremental. El capacitor del banco es independiente y se conecta entre VOUT y tierra. [Esquema netlistado](<../../../Etapa22_20261127T030801Z_Act32_OPAMP_2STAGE/20261127T032118198076986Z_principal/OPAMP_2STAGE.spice>) · Cotejo MIM y MOS (referencia histórica)

## Modelo aproximado de pequeña señal

Sea (g_{m,in}) la transconductancia de las dos unidades de una rama de entrada. Con espejo ideal 1:1, (G_1 ≈  g_{ds,M2}+g_{ds,M4}) y (G_2 ≈  g_{ds,M7}+g_{ds,M8}), sumando unidades en paralelo. Entonces (A_1 ≈ -g_{m,in}/G_1), (A_2 ≈ -g_{m,M7}/G_2), (A_d ≈  A_1A_2) y (R_{out} ≈ 1/G_2). Se desprecia la dinámica del espejo y la modulación de modo común en esta aproximación. La simulación incluye (g_{mb}), (g_{ds}) y los nodos de cuerpo y cola. Con los parámetros post-layout de reposo, el cálculo da −73.29 V/V, −135.50 V/V y 405 kΩ. La medida a 1 Hz da −72.89 V/V, −135.28 V/V y 410 kΩ.

Para capacitancias concentradas (C_1) en N1 y (C_2) en VOUT, con CL incluida en (C_2), el denominador aproximado es

```text
D(s)=G_1G_2+s[G_1(C_2+C_c)+G_2(C_1+C_c)+g_{m,M7}C_c]
+s^2[C_1C_2+C_c(C_1+C_2)].
```

La multiplicación Miller aumenta la capacitancia vista por N1 aproximadamente a (C_1+C_c(1+|A_2|)) a baja frecuencia. Con polos separados, (f_{p1} ≈  G_1G_2/(2π g_{m,M7}C_c)), (f_u ≈  g_{m,in}/(2π C_c)) y (f_{p2} ≈  g_{m,M7} C_c/[2π(C_1C_2+C_c(C_1+C_2))]). El término de paso directo genera un cero en el semiplano derecho cerca de (f_z=g_{m,M7}/(2π C_c)). El modelo nominal RC da estimaciones de 1.13 kHz, 11.20 MHz y 54.2 MHz respectivamente para (f_{p1}), (f_u) y (f_z). Se miden 1.103 kHz de banda abierta y 11.031 MHz de ganancia unitaria abierta. Si se aproxima la fase adicional de todos los polos no dominantes por un solo polo, el cruce de lazo y el cero estimado sugieren un polo equivalente del orden de 66 MHz. El nodo NX, las capacitancias BSIM4 y el RC también aportan fase. El valor de 66 MHz es una inferencia del modelo reducido.

La corriente disponible para cargar Miller da |SR| ≲ Icola/Cc cuando el diferencial dirige casi toda la cola hacia una rama y la salida puede suministrar la corriente exigida. La estimación nominal es 8.48 V/µs. La simulación post-layout da +8.11 y −7.87 V/µs medidos entre el 20 y el 80 % de un escalón de 400 mV, con intervalos de pendiente casi constante en ambos sentidos. Para un escalón de 20 mV la pendiente 20–80 % es aproximadamente 1.0 V/µs. [Transitorio grande](<../../../Etapa22_20261127T030801Z_Act32_OPAMP_2STAGE/20261127T032118198076986Z_principal/escalon_grande_comparado.svg>)

## Medición y estabilidad

**DC.** El banco de seguidor establece el reposo a 1.03 V. Su punto de operación determina los voltajes individuales de entrada, que se congelan en el banco abierto. La ganancia abierta se mide con +0.5 V AC en VINP y −0.5 V AC en VINN, para 1 V diferencial linealizado. Se barre VDIFF alrededor del centro. Con ambas entradas iguales a su modo común nominal, VOUT cae a unos 82 mV post-layout. Para ICMR y excursión, un actuador externo de ganancia DC de 500 V/V y límite diferencial de ±0.2 V lleva la salida a un objetivo. Para ICMR se barre el modo común, con objetivo de salida fijo a 1.03 V. Para la excursión se barre el objetivo, con modo común fijo a 1.03 V. El barrido DC toma puntos cada 5 mV en ambas direcciones desde el nominal. El offset es el diferencial VINP−VINN que demanda el actuador al objetivo de 1.03 V. El error de servo es de cerca de 1.1 µV y el offset RC es +0.558 mV. El resultado es nominal sistemático y no incluye desajuste estadístico. [Barridos DC](<../../../Etapa22_20261127T030801Z_Act32_OPAMP_2STAGE/20261127T032118198076986Z_principal/curvas_dc.svg>)

**Lazo.** En el seguidor, la fuente serie entre VINN y VOUT tiene DC = 0 y AC = 1. Une ambos terminales en DC y mantiene el camino de corriente entre ellos con el capacitor externo en VOUT. Con VINP a tierra AC se mide (T=-VOUT/VINN). En cada frecuencia la corriente de entrada retorna al nodo de salida por la fuente de prueba. De la relación (Vprueba=VINN-VOUT=(1+T)VINN) se obtiene el retorno del lazo de tensión cargado en esta conexión. Se interpolan todos los cruces en log(f), usando fase desenvuelta y comprobando sus sentidos. En el circuito nominal hay un cruce descendente de 0 dB y la fase allí es −110.91°. La magnitud del lazo al cruzar −180° da GM de 12.44 dB. El barrido cubre 1 Hz–10 GHz. La ganancia abierta se mide por separado con las fuentes independientes y el mismo reposo DC. Bode abierto (referencia histórica) · Retorno de lazo (referencia histórica) · Seguidor en AC (referencia histórica)

**Rechazo e impedancia.** CMRR = (20log₁₀|A_d/A_{cm}|) con 1 V AC común en ambas entradas y VDD sin estímulo. PSRR de lado alto referido a entrada = (20log₁₀|A_d/A_{vdd}|), aplicando 1 V AC a VDD con entradas a tierra AC y corriente externa IREF sin componente AC. El resultado se refiere a una referencia de corriente ideal y al GND que se usa como retorno. El rechazo de salida del seguidor usa (-20log₁₀|VOUT/VDD|). La resistencia de salida en lazo abierto se obtiene con inyección de 1 A AC normalizada hacia VOUT a 1 Hz y (Z=VOUT/I), CL nominal conectada. En ambas instancias de rechazo el estímulo se aplica después de fijar la polarización DC. El estímulo común produce una respuesta de magnitud finita y bien resuelta de alrededor de 9.82 V/V. [Rechazos y Rout](<../../../Etapa22_20261127T030801Z_Act32_OPAMP_2STAGE/20261127T032118198076986Z_principal/rechazos_rout.svg>)

**Transitorio.** El seguidor usa un seno de 10 mV pico a 1 MHz centrado en 1.03 V. El cálculo FFT emplea seis periodos completos de la parte asentada y los armónicos 2–10. Los escalones bidireccionales de 20 mV y 400 mV usan flancos de 0.2 ns. Ambos extremos de 400 mV, 0.89 y 1.29 V, caen en la ventana nominal del seguidor. El asentamiento es la primera entrada definitiva a ±1 % de la amplitud final observada durante 0.8 µs. El sobreimpulso usa esa amplitud y se conserva en los CSV con el valor del simulador. El mayor sobreimpulso de estos ensayos es inferior a 0.001 %. Se aplican además 1.7 y 0.45 V para medir recuperación desde fuera de la ventana lineal. Con RC, la salida se recuperó en 78.8 y 84.2 ns a ±2 mV de su reposo. [Escalón pequeño](<../../../Etapa22_20261127T030801Z_Act32_OPAMP_2STAGE/20261127T032118198076986Z_principal/escalon_pequeno_comparado.svg>) · [Seno](<../../../Etapa22_20261127T030801Z_Act32_OPAMP_2STAGE/20261127T032118198076986Z_principal/seno_comparado.svg>) · [Recuperación](<../../../Etapa22_20261127T030801Z_Act32_OPAMP_2STAGE/20261127T032118198076986Z_principal/recuperacion_comparado.svg>)

## Selección de Cc

| Cc de exploración | Rz | PM a 10 fF | PM a 100 fF | PM a 1 pF | Cruce a 100 fF |
|---:|---:|---:|---:|---:|---:|
| 250 fF | 0 | 56.20° | 50.69° | 26.68° | 39.59 MHz |
| 500 fF | 0 | 66.53° | 63.91° | 45.04° | 21.28 MHz |
| 1 pF | 0 | 72.27° | 71.06° | 60.18° | 10.90 MHz |
| 1.5 pF | 0 | 74.26° | 73.49° | 66.13° | 7.31 MHz |
| 500 fF | 3 kΩ | 78.07° | 75.36° | 54.33° | 20.96 MHz |
| MIM 982.5 fF + RC | 0 | 70.33° | 69.09° | 58.04° | 10.96 MHz |

Los candidatos barriendo Cc ideal conservan la polarización y cambian solo la rama de compensación. Todos mostraron un solo cruce y márgenes positivos en las cargas ensayadas. 250 fF carece del margen nominal preferido y da apenas 26.68° a 1 pF. El cero puede anularse colocando (R_z ≈  1/g_{m,M7}), aproximadamente 2.99 kΩ. En el modelo reducido (s_z ≈  [C_c(1/g_m-R_z)]^{-1}), con cambio de semiplano cuando (R_z) excede (1/g_m). La variante de 500 fF y 3 kΩ mejora el margen frente a 500 fF solo y alcanza 54.33° a 1 pF. El MIM de 982.5 fF cumple el objetivo nominal con holgura usando un solo pasivo. Frente a 1.5 pF conserva cerca de 11 MHz de cruce, con costo de 8° aproximadamente a 1 pF. La potencia DC permanece esencialmente fijada por los espejos. [Barrido de compensación](<../../../Etapa22_20261127T030801Z_Act32_OPAMP_2STAGE/20261127T032118198076986Z_principal/pre/compensacion.csv>) · [Curvas](<../../../Etapa22_20261127T030801Z_Act32_OPAMP_2STAGE/20261127T032118198076986Z_principal/compensacion.svg>)

## Comparación nominal

| Magnitud | Pre | Post RC |
|---|---:|---:|
| VOUT / N1 (V) | 1.02946 / 0.64465 | 1.02944 / 0.64408 |
| Offset sistemático (mV) | +0.538 | +0.558 |
| Ganancia A1 / A2 (V/V) | −73.41 / −135.57 | −72.89 / −135.28 |
| Ganancia abierta (V/V) | 9 953 | 9 862 |
| Ganancia abierta (dB) | 79.959 | 79.879 |
| Ancho de banda abierto (kHz) | 1.101 | 1.103 |
| Ancho de banda del seguidor (MHz) | 19.218 | 20.324 |
| UGB abierto / cruce de lazo (MHz) | 11.145 / 11.095 | 11.031 / 10.964 |
| PM / GM (° / dB) | 70.94 / 12.73 | 69.09 / 12.44 |
| Asentamiento pequeño +/− (ns) | 45.17 / 44.99 | 40.78 / 40.85 |
| Asentamiento grande +/− (ns) | 71.33 / 72.88 | 67.61 / 71.59 |
| Slew efectivo grande +/− (V/µs) | +8.17 / −7.97 | +8.11 / −7.87 |
| Rout (kΩ) | 404.25 | 409.67 |
| Consumo (µW) | 75.64 | 75.50 |
| CMRR a 1 Hz (dB) | 60.15 | 60.03 |
| PSRR referido a entrada a 1 Hz (dB) | 57.20 | 57.09 |
| PSRR del seguidor en salida (dB) | 57.20 | 57.10 |
| THD del seguidor (%) | 0.00372 | 0.00403 |
| Ganancia del seguidor a 1 MHz (V/V) | 0.99756 | 0.99782 |
| ICMR y ventana de seguidor (V) | 0.870–1.315 | 0.870–1.315 |
| Excursión saturada a VCM fijo (V) | 0.180–1.640 | 0.180–1.640 |

El RC reduce en 0.08 dB la ganancia y en 1.84° el margen de fase nominal. Se mantienen todos los límites declarados. La excursión de fuente común a VCM fijo es mayor que la ventana en seguidor, limitada por el diferencial y la cola. La prueba de sobreexcitación corresponde a excursiones fuera del rango de pequeña señal. Comparación con diferencias y unidades (referencia histórica) · [Criterios evaluados](<../../../Etapa22_20261127T030801Z_Act32_OPAMP_2STAGE/20261127T032118198076986Z_principal/validacion_electrica.json>)

## Evidencia física

Layout plano de una celda. Los NMOS de entrada y el espejo PMOS implementan A–B–B–A con paso uniforme y la misma orientación dentro de cada grupo. La interdigitación iguala los centroides horizontales del canal. Cada dispositivo tiene tap de cuerpo y los dos dedos largos tienen contactos de puerta por ambos extremos. Hay cinco pozos n y 12 taps. Las columnas M1 llegan a barras M2, con extensión de N1 al MIM M3/M4. El banco de carga queda fuera del integrado. La diferencia de longitud entre rutas VINP/VINN y la topología de drenajes deja asimetría residual, visible en las capacitancias extraídas. Se usaron unidades geométricas iguales para los pares y no se colocaron dummies. El centro geométrico y la orientación común reducen la sensibilidad a gradientes espaciales. Los efectos de borde y el desajuste de fabricación quedan fuera de las pruebas.

Magic aplicó `drc(full)` con cero violaciones. El netlist para LVS usa solo dispositivos. La extracción `ngspice()` conserva capacitancia y acoplamiento con umbrales de R y C en cero, `extresist` distribuida, simplificación de Magic activa y umbrales de retardo y resistencia en cero. Se preservan los archivos `.ext`, `.res.ext` y los dos netlists originales. La copia de simulación permuta D/S de los MOS al orden del esquema, con permutación simultánea de AD/AS y PD/PS. Conserva los 1 072 resistores, 429 capacitores parásitos, MOS y MIM. El log registra un aviso de VDD durante un pase intermedio de extresist. El `.res.ext` final ancla VDD en su rectángulo de puerto M2 y el cotejo comprueba la conectividad de todos los terminales a una única red de alimentación. DRC y extracción (referencia histórica) · Cotejo RC (referencia histórica)

Netgen acredita coincidencia única con `sky130A_setup.tcl`. Se conserva la equivalencia de los seis puertos, cuerpos y dimensiones, incluido el MIM de 22 × 22 µm. La reducción de cuatro pares en paralelo queda en el informe, y el cotejo independiente compara los 12 MOS físicos antes de esa reducción. KLayout inspecciona la celda superior, los seis puertos M2, los 12 canales, el área MIM y las capas. La caja envolvente es 96.4 × 47.7 µm. Una reimportación independiente del GDSII obtuvo DRC cero y LVS de coincidencia única. LVS (referencia histórica) · GDSII y huella (referencia histórica) · KLayout (referencia histórica) · [LVS del GDSII](<../../../Etapa22_20261127T030801Z_Act32_OPAMP_2STAGE/20261127T032118198076986Z_principal/fisico/reimportado/OPAMP_2STAGE_gds_lvs.out>)

## Carga, PVT y alcance

| Modelo RC | Carga | Ganancia abierta (dB) | PM (°) | Cruce (MHz) | Margen BSIM4 mínimo (mV) | IDD (µA) |
|---|---:|---:|---:|---:|---:|---:|
| TT · 1.8 V · 27 °C | 10 fF | — | 70.33 | 10.983 | 131.09 | 41.94 |
| TT · 1.8 V · 27 °C | 100 fF | 79.88 | 69.09 | 10.964 | 131.09 | 41.94 |
| TT · 1.8 V · 27 °C | 1 pF | — | 58.04 | 10.536 | 131.09 | 41.94 |
| SS · 1.71 V · 85 °C | 100 fF | 76.17 | 69.19 | 9.460 | 95.88 | 41.77 |
| FF · 1.89 V · 0 °C | 100 fF | 82.52 | 69.04 | 11.975 | 159.77 | 41.64 |
| TT · 1.65 V · 85 °C | 100 fF | 74.18 | 69.05 | 9.723 | 124.37 | 41.11 |

En todas las condiciones PVT ensayadas con 100 fF, los dispositivos conservaron saturación en reposo y el lazo presentó un cruce con GM superior a 12 dB. A 1 pF el margen queda por debajo de 60° y por encima de 0°, con GM de 11.54 dB. A 100 fF, el caso de menor margen de saturación fue SS a 1.71 V y 85 °C. La validación PVT es una muestra con IREF ideal fija. La dispersión por desajuste, ruido, integridad de una referencia de corriente real y condiciones de fabricación quedan fuera del alcance. PVT y cargas pre/post (referencia histórica)

## Procedencia y reproducción

Se guardaron el predimensionamiento, un netlist inicial con advertencias eléctricas de Xschem, un primer layout con cuatro infracciones locales de solape vía M1/M2 y el candidato integrado que resolvió ambas incidencias. Los bancos finales dibujan las fuentes y la carga como componentes. La pista TAIL se amplió en el cruce con la vía extrema y la etiqueta VDD se situó junto a su vía. La inspección Windows de prueba dentro del sandbox registró el error WSL de socket y la inspección autorizada posterior tuvo éxito. Las imágenes y logs de la inspección final se conservan en las dos corridas verificadas.

Los cinco bancos netlistados desde Xschem se ejecutaron directamente con Ngspice. El flujo documenta las versiones, argumentos, estados de salida y rutas en cada corrida fechada. Los scripts de extracción, GDS, reimportación, enumeración del PDK y arranque de KLayout proceden de la Etapa 21, adaptados al top y a la inspección del nuevo integrado. La reproducción independiente genera nuevamente los bancos, el layout, los netlists, DRC, LVS, GDSII y las medidas nominales, en un directorio distinto. Netlistados directos (referencia histórica) · Comandos y códigos de salida (referencia histórica) · Corrida de reproducción (referencia histórica) · [Cotejo cuantitativo](<../../../Etapa22_20261127T030801Z_Act32_OPAMP_2STAGE/COTEJO_REPRODUCCION.csv>)

Reproducción nominal desde la unidad:

~~~bash
bash scripts/reproducir.sh
~~~

El script comprueba la huella de entradas y modelos. Emplea las herramientas locales con `PDK_ROOT=/usr/local/share/pdk` y `PDK=sky130A`. La ejecución usa NumPy y Matplotlib para las tablas y gráficas, y la API nativa de KLayout. El opcional `bash scripts/klayout_windows.sh /ruta/al/OPAMP_2STAGE.gds` genera la comprobación Windows en el directorio de la corrida si WSL autoriza interoperabilidad. Manifiesto de entradas (referencia histórica) · Modelos (referencia histórica) · Manifiesto principal (referencia histórica) · Manifiesto de reproducción (referencia histórica)

El cotejo final acredita 96 medidas en sus tolerancias y reproduce la geometría GDSII por SHA-256 de formas y etiquetas. Magic renumera nodos internos y puede simplificar el trazado resistivo de forma diferente entre corridas. Se verificaron independientemente la conectividad y propiedades de los dos RC y se conservaron ambos netlists originales. [Registro del cotejo](<../../../Etapa22_20261127T030801Z_Act32_OPAMP_2STAGE/COTEJO_REPRODUCCION.log>)

## Fases de trabajo

- **A · Auditoría y diseño eléctrico.** Procedencia del antecedente, polaridad y dimensionamiento inicial. [Auditoría](<../../../Etapa22_20261127T030801Z_Act32_OPAMP_2STAGE/AUDITORIA_1_ETAPA.md>)
- **B · Pre-layout.** Punto de reposo, caracterización eléctrica y selección de Cc. Resumen pre (referencia histórica)
- **C · Verificación física.** Layout, DRC, dispositivos, extracción RC, LVS e inspección KLayout. Carpeta física (referencia histórica)
- **D · Post-layout.** Cotejo eléctrico con condiciones equivalentes y márgenes. Datos comparativos (referencia histórica)
- **E · Reproducción e integración.** Corrida independiente, estado canónico, catálogo y comprobación de rutas. El acceso es `circuitos → 4 → 32 → 2`. El antecedente sigue en la variante 1. [Reproducción](<../../../Etapa22_20261127T030801Z_Act32_OPAMP_2STAGE/COTEJO_REPRODUCCION.log>) · Integración (referencia histórica) · Comprobación del visor (referencia histórica)
