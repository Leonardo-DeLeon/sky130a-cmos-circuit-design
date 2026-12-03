# Etapa 20 · Actividad 29 · Seguidor de fuente SKY130A

**COMPLETA.** Revisión `20261127T015532237141882Z_principal`, celda `SOURCE_FOLLOWER`. El PDF oficial, sección IV, página 2, identifica el «Seguidor de fuente» y pide «Adaptación de impedancias». El seguidor integrado entrega 0.845585 V/V, 3.312 kΩ de resistencia de salida y aproximadamente 21.0 MΩ de impedancia de entrada a 1 MHz. El DRC completo, LVS integrado, inspección KLayout, reimportación GDSII y reproducción independiente acreditan la entrega. [PDF y procedencia](referencias/PROCEDENCIA.md) · [Matriz](MATRIZ.md) · [Criterios](referencias/CRITERIOS.md)

## Arquitectura y dimensionamiento

| Dispositivo | Drenador | Puerta | Fuente | Cuerpo | W/L (µm/µm) |
|---|---|---|---|---|---:|
| M1 `nfet_01v8` | VDD | VIN | VOUT | GND | 8/0.50 |
| M2 `nfet_01v8` | VOUT | VBIAS | GND | GND | 4/1.00 |

M1 es un amplificador de drenador común. Cuando VIN aumenta, M1 entrega más corriente y su fuente se eleva hasta recuperar el equilibrio con M2. El aumento de VOUT reduce la variación de VGS1 y estabiliza el seguimiento. M2 actúa como sumidero en saturación. Su corriente cambia ligeramente con VOUT por gds2 y baja al entrar en triodo. El PDK admite ambos cuerpos sobre el sustrato común, con dos taps p+ a GND. El DUT contiene ambos MOS. VDD, VIN, VBIAS ideal y las cargas de prueba están en el banco. [Esquema](diseno/SOURCE_FOLLOWER.sch) · [Símbolo](diseno/SOURCE_FOLLOWER.sym) · [Banco](diseno/SOURCE_FOLLOWER_TEST.sch)

Se compararon cinco pares de W/L en 21 valores de VBIAS con TT, 1.8 V, 27 °C y VIN = 1.35 V. Con VBIAS = 0.75 V, M1 8/0.5 µm y M2 4/1 µm dan ≈14.4 µA. Acortar M1 de 1 a 0.5 µm con W fijo mejora gm y reduce Rout. El par de 4/1 y 2/1 µm reduce consumo a costa de mayor Rout. Los candidatos con M2 4/2 µm reducen corriente a VBIAS común y necesitan elevar VBIAS para una corriente comparable. La revisión escogida conserva dos dispositivos de un dedo y separa el ajuste de VBIAS de la demostración del seguidor. Un aumento de corriente al elevar VBIAS reduce Rout localmente a costa de consumo y margen inferior por el aumento de Vdsat2. [Barrido de tamaños](20261127T014807Z_dimensionamiento/dimensionamiento.csv) · [Barrido de VBIAS](20261127T015532237141882Z_principal/barrido_vbias.svg)

Se fijaron VIN = 1.35 V y VBIAS = 0.75 V para centrar aproximadamente VIN dentro del tramo útil y conservar margen de M2 para ambos semiciclos con VIN dentro de 0–1.8 V. VOUT se establece en 0.571 V por el equilibrio de corriente y el VGS de M1. La caída DC VIN−VOUT vale unos 0.779 V, con una pequeña contribución de las resistencias internas. El consumo post-layout en reposo es 25.765 µW, calculado como VDD por la corriente del suministro en el DUT.

## Fundamento y adaptación de impedancias

En pequeña señal a baja frecuencia, VDD, VBIAS y los cuerpos están a tierra AC. Al linealizar la corriente de M1 se usan `gm1 = ∂ID1/∂VGS1`, `gmb1 = ∂ID1/∂VBS1` y `gds1 = ∂ID1/∂VDS1`. Al subir vout, las tres tensiones incrementales de M1 disminuyen, y la corriente de M2 aumenta en gds2·vout. La ecuación nodal es

```text
Q = gm1 + gmb1 + gds1 + gds2
gm1 · vin + iinyección ≈ (Q + GL) · vout
Av ≈ gm1 / (Q + GL)
Rout ≈ 1 / (Q + GL)
```

Aquí GL = 0 para el DUT a baja frecuencia y GL = 1/RL para la prueba con resistencia referida a una fuente ideal. La derivación toma tierra AC ideal en los puertos de polarización y desprecia RC distribuida y capacitancias de dispositivos. Las capacitancias producen transferencia compleja y aportan el polo dominante y acoplamientos directos. En el circuito extraído los terminales internos de fuente, cuerpo y alimentación ven impedancias finitas, incluidas las de metal y sustrato. El punto de operación post-layout dio gm1 = 256.491 µS, gmb1 = 43.604 µS, gds1 = 1.827 µS y gds2 = 1.409 µS. De ahí salen 0.845581 V/V y 3.2967 kΩ. Ngspice midió 0.845585 V/V y 3.3121 kΩ. La diferencia en Rout es 0.46 %. Omitir gmb1 daría ≈0.9875 V/V a partir de los mismos parámetros.

El término gmb1 refleja que VBS1 disminuye cuando sube la fuente con el cuerpo fijo. En reposo post-layout, VBS1 = −0.57143 V y Vth1 = 0.73569 V. En el ensayo del modelo aislado, con VGS y VDS fijos en 0.77884 y 1.22884 V, Vth subió de 0.61792 a 0.73543 V al variar VBS de 0 a −0.57 V. ID bajó de 65.73 a 14.45 µA. VBS2 queda cerca de cero, con una caída de sustrato y conexiones extraídas. El cuerpo del seguidor tiene su conexión física a GND durante todo el flujo. BSIM4 de reposo (referencia histórica) · [Barrido aislado de VBS](20261127T015656Z_efecto_cuerpo/cuerpo.csv)

El banco mide corriente DC de puerta nula a la precisión entregada por el modelo. A 1 MHz, `Yin = −I(VIN)/V(VIN)` es principalmente capacitiva, con 7.579 fF equivalentes en post-layout. La magnitud de Zin es 20.999 MΩ. Eso supone más de 6,300 veces el Rout de baja frecuencia. Esta diferencia permite que una fuente de alta impedancia controle cargas moderadas a través del seguidor. La salida conserva su desplazamiento DC y una ganancia inferior a la unidad. Rout se mide con 1 µA AC desde tierra hacia VOUT y VIN en tierra AC, manteniendo VIN y VBIAS en sus valores de reposo. La pendiente local se obtiene de `Re(VOUT/IAC)` a 1 kHz. El cociente estático VOUT/IDD vale cerca de 39.9 kΩ. [Admitancia de entrada](20261127T015532237141882Z_principal/post/yin.tsv) · [Inyección AC](20261127T015532237141882Z_principal/post/rout.raw)

## Caracterización y comparación a polarización común

Todas las medidas comparables emplean TT, VDD = 1.8 V, 27 °C, VIN de reposo = 1.35 V y VBIAS = 0.75 V. La carga nominal es un capacitor externo de 10 fF. La revisión post-layout usa el mismo punto de polarización externo.

| Magnitud | Pre-layout | Post-layout RC |
|---|---:|---:|
| VOUT de reposo (V) | 0.571157 | 0.571211 |
| IDD (µA) | 14.3972 | 14.3139 |
| Consumo estático (µW) | 25.9149 | 25.7651 |
| VIN−VOUT (V) | 0.778843 | 0.778789 |
| Av diferencial DC (V/V) | 0.845578 | 0.845585 |
| Av AC de baja frecuencia (V/V) | 0.845578 | 0.845585 |
| Av AC de baja frecuencia (dB) | −1.45693 | −1.45685 |
| Rout medido (kΩ) | 3.2819 | 3.3121 |
| C equivalente de entrada a 1 MHz (fF) | 6.8095 | 7.5791 |
| Zin a 1 MHz (MΩ) | 23.372 | 20.999 |
| VGS1 / Vth1 (V) | 0.778843 / 0.735636 | 0.778569 / 0.735686 |
| VGS2 / Vth2 (V) | 0.749999 / 0.594250 | 0.749575 / 0.594359 |
| Vdsat1 / Vdsat2 (V) | 0.086731 / 0.153428 | 0.086566 / 0.153072 |
| Márgenes VDS−Vdsat de M1 / M2 (V) | 1.14211 / 0.41773 | 1.14179 / 0.41729 |
| Intervalo útil de VIN DC (V) | 0.892–1.800 | 0.893–1.800 |
| Tramo útil de VOUT DC (V) | 0.19005–0.95508 | 0.19091–0.95514 |
| Excursión DC útil pico a pico (V) | 0.76504 | 0.76424 |
| Corte a −3 dB con 10 fF (GHz) | 2.05943 | 1.61161 |
| Corte a −3 dB con 50 fF (MHz) | 716.56 | 669.12 |
| Corte a −3 dB con 100 fF (MHz) | 407.92 | 392.21 |

La corriente disminuyó 0.58 % y Rout aumentó 0.92 %. Las caídas resistivas alteran VGS y VBS internos del sumidero. La ganancia varió unos 7.6 µV/V. El ancho de banda cayó 21.7 %, 6.6 % y 3.9 % al aumentar la carga de 10 a 50 y 100 fF. La contribución relativa de las capacitancias extraídas disminuye cuando domina la carga externa. La resistencia distribuida de puerta y sustrato y la geometría real de unión también alteran la dinámica. [Comparación tabular](20261127T015532237141882Z_principal/comparacion_pre_post.csv)

### DC

Se aceptaron 1,801 puntos por VBIAS, cinco valores por modelo, con comprobación de abscisa, VIN y VBIAS a 10 nV. Cada fila conserva corriente, dVOUT/dVIN, VGS, VBS, Vth, Vdsat, gm, gmb, gds y región. Se etiqueta bajo umbral si VGS ≤ Vth, triodo cuando VGS > Vth y VDS < Vdsat, y saturación cuando ambas condiciones de conducción y VDS ≥ Vdsat se cumplen. El intervalo útil exige además VGS−Vth ≥ 20 mV, VDS−Vdsat ≥ 30 mV y dVOUT/dVIN ≥ 0.80 V/V. A VBIAS = 0.68 V, el margen de VGS de M1 no alcanza los 20 mV requeridos. Subir VBIAS de 0.72 a 0.82 V eleva IDD post-layout de 10.08 a 27.46 µA y reduce la excursión DC útil de 0.798 a 0.687 V. El límite superior consignado es el fin del barrido a 1.8 V. [Datos DC post-layout](20261127T015532237141882Z_principal/post/dc.csv) · [Gráfica DC](20261127T015532237141882Z_principal/barrido_dc.svg)

### AC y carga resistiva

Se barrió 1 kHz–100 GHz, 100 puntos por década. El ancho de banda corresponde al primer cruce de magnitud a −3 dB respecto de la ganancia a 1 kHz. Los tres casos mantuvieron parte real positiva de la transferencia hasta su corte y fase cercana a 0° en baja frecuencia. Una carga de 100 kΩ permite observar efectos incrementales porque su conductancia de 10 µS equivale a cerca de 3.3 % de la conductancia de salida nominal. Conectada directamente a GND, extrae unos 5.55 µA en DC y en post-layout desplaza VOUT a 0.55504 V e IDD a 19.841 µA. Av baja a 0.82467 V/V. Si el extremo de los 100 kΩ se fija a la tensión de salida sin carga del modelo, mantiene el punto DC y agrega la misma conductancia AC. Av baja entonces a 0.81848 V/V. El cambio de gm1 con la carga a GND explica que su ganancia sea ligeramente mayor que en el caso de polarización preservada. [Bode magnitud](20261127T015532237141882Z_principal/bode_magnitud.svg) · [Bode fase](20261127T015532237141882Z_principal/bode_fase.svg) · [AC resistiva](20261127T015532237141882Z_principal/post/banco_carga_resistiva.spice)

### Transitorio

Se ensayaron senos nominales de 1, 10, 50, 100, 200, 280, 320, 360, 400 y 450 mV pico. A 1 MHz hay un margen de 392 veces respecto del menor corte observado (100 fF, post-layout). Se puntúan cuatro períodos asentados, con 1 ns por muestra, armónicos 2–10 y referencia AC a 1 MHz. Todos los senos nominales cumplieron THD ≤ 1 %, error de magnitud ≤ 2 %, error de fase ≤ 1° y los márgenes BSIM4. A 1 mV pico, la ganancia sigue a AC con fase aproximadamente −0.028° en post-layout. En el ensayo nominal de 450 mV pico, el mayor dentro de los rieles a este punto de reposo, se obtuvieron 0.75862 Vpp de salida, 0.6080 % THD, −0.2080 % de error de magnitud, −0.00027° de error de fase y un margen mínimo de VDS−Vdsat2 de 42.63 mV. El offset medio fue 0.77661 V. La amplitud queda vinculada a la polarización y carga ensayadas.

Con entrada centrada en 1.20 V y 550 mV pico, VIN recorre 0.65–1.75 V. La salida se comprime al acercarse a 34.3 mV y el margen de M2 cae a −119.3 mV. M2 entra en triodo en 1,108 de 4,000 muestras asentadas y THD sube a 3.61 %. Este ensayo evidencia el límite inferior de cumplimiento de la etapa. Un escalón externo de carga de 2 µA redujo la salida post-layout 6.30 mV y esta recuperó su reposo tras retirar la carga. La pendiente por escalón finito fue 3.15 kΩ. [Transitorios](20261127T015532237141882Z_principal/transitorios.svg) · [Distorsión](20261127T015532237141882Z_principal/distorsion.svg) · [Escalón](20261127T015532237141882Z_principal/escalon_carga.svg) · [Medidas por amplitud](20261127T015532237141882Z_principal/post/transitorio_medidas.csv)

## Implementación física

Magic enruta en LI y metal1 con contactos a puertas, difusiones y dos taps p+. M1 está arriba, M2 abajo. El lateral derecho une VOUT, la columna izquierda lleva GND a ambos taps y a la fuente de M2. VIN y VBIAS se contactan por los extremos de sus puertas. VDD entra a la difusión izquierda de M1. `drc(full)` obtuvo cero violaciones. Netgen confirmó de forma única dos NMOS, cinco redes, cinco puertos y propiedades de dispositivos con el setup del PDK. El modelo NMOS figura como primitiva del PDK en el informe. La verificación dimensional cotejó W/L y multiplicidad y la geometría del GDSII cotejó ambos canales. [Layout](20261127T015532237141882Z_principal/fisico/SOURCE_FOLLOWER.mag) · [DRC](20261127T015532237141882Z_principal/fisico/magic.log) · [LVS](20261127T015532237141882Z_principal/fisico/SOURCE_FOLLOWER_lvs.out)

Se guardaron las extracciones de dispositivos y RC por separado. `ngspice()` es el estilo de extracción. El RC incluye capacitancia, acoplamiento y resistencia distribuida con umbrales C/R y de extresist en cero y simplificación activa. Magic extrajo las cinco redes, con 166 resistores y 14 capacitores en la corrida principal. En la entrada, el tramo VIN–puerta es 592.7 Ω. Los tramos de VOUT a fuente de M1 y drenador de M2 miden 15.34 y 29.93 Ω. VOUT suma 2.509 fF extraídos a GND más 0.305 fF a VIN, 0.374 fF a VDD y 0.213 fF a VBIAS. Son los componentes externos a los modelos BSIM4 de los MOS. Los parámetros de área de difusión de M1 fueron 2.32 µm² por terminal en pre-layout y 4 µm² en la extracción. Netgen permite la permutación de D/S del NMOS simétrico. La copia de simulación conserva el RC original y ajusta únicamente el orden D/S de M1 y las propiedades asociadas para leer los parámetros BSIM4 con la convención del esquema. [RC original](20261127T015532237141882Z_principal/fisico/SOURCE_FOLLOWER_RC.spice) · [RC simulado](20261127T015532237141882Z_principal/fisico/SOURCE_FOLLOWER_RC_sim.spice) · [Conectividad](20261127T015532237141882Z_principal/fisico/conectividad_rc.json)

El GDSII tiene una celda plana, dos canales, dos taps, cinco pines y 12 pares capa/tipo. KLayout registró caja de −1.500, −0.750 a 1.625, 14.725 µm, DBU de 0.001 µm, capas y posición de los puertos. Se inspeccionó con KLayout nativo y se abrió la misma revisión en KLayout de Windows. El SHA-256 del GDSII es `7831b6dfe47ee5f6975c44013986e430968bf671c84031ec1307d1cf581b6e68`. La reimportación aislada pasó DRC completo con 0 errores y LVS único frente al esquema. [GDSII](20261127T015532237141882Z_principal/fisico/SOURCE_FOLLOWER.gds) · [Captura KLayout](20261127T015532237141882Z_principal/fisico/SOURCE_FOLLOWER_klayout.png) · [KLayout Windows](20261127T015837Z_klayout_windows/klayout.log) · [DRC reimportado](20261127T015532237141882Z_principal/fisico/reimportado/magic.log) · [LVS reimportado](20261127T015532237141882Z_principal/fisico/reimportado/SOURCE_FOLLOWER_gds_lvs.out)

## Reproducción y entrega

La reproducción independiente (referencia histórica) regeneró los bancos Xschem y SPICE, layout, DRC, extracción, post-layout, LVS, GDSII, reimportación e inspección. Pasaron 748 cotejos eléctricos y 11 físicos conforme a los umbrales establecidos. Los límites de la región DC, la excursión nominal, la sobrecarga y las regiones se reprodujeron. El cambio máximo de ancho de banda fue 220 Hz, el de Rout 0.00060 Ω y el de THD 1.5×10⁻⁸ puntos porcentuales. El segundo GDSII conserva la misma geometría y difiere solo en los registros de fecha. Los RC tienen 166 y 167 resistores por segmentación de GND, conservan los 14 capacitores y el mismo circuito al reducir las redes. [Cotejo](cotejo_reproduccion.json) · [Detalle](cotejo_reproduccion.csv) · [Registros GDSII](cotejo_gds_registros.json)

El lanzador `circuitos` presenta esta revisión en **4 → 29**. La opción de reproducción ejecuta `scripts/reproducir.sh` con confirmación explícita y crea una nueva carpeta fechada en esta unidad. Los bancos DC, AC y transitorio se generan en cada corrida y sus rutas de entrada y salida quedan en el log. Las gráficas, los datos en CSV y los RAW de Ngspice se conservan con ambas corridas, junto con los [incidentes resueltos](INCIDENCIAS.md) y los manifiestos de [entradas](SHA256_ENTRADAS.txt) y [entrega](SHA256SUMS.txt).

El banco exportado de Xschem se ejecutó también de forma independiente con `ngspice -b -r`, con 1 punto OP, 1,801 muestras DC, 801 muestras AC y 8,008 muestras transitorias en su RAW. Se comprobó el menú con carga de ondas, consulta de informe y matriz y cancelación de reproducción sin confirmación. El verificador del visor comprobó 1,577 rutas y 85 enlaces con cero incidencias de archivos o herramientas. La prueba por terminal se complementó con la apertura de esquema y banco en Xschem y del layout en Magic desde el menú de la actividad 29 mediante WSLg. Banco Xschem ejecutado (referencia histórica) · Verificación del visor (referencia histórica) · Prueba de menús (referencia histórica) · Apertura gráfica WSLg (referencia histórica) · Estado canónico (referencia histórica)
