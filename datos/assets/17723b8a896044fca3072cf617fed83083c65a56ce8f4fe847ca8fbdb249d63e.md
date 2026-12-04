# Etapa 21 · Fuente de corriente CMOS SKY130A

**COMPLETA · actividad 31 · revisión 20261127T025526509781999Z_principal · top CURRENT_SOURCE.** A TT, 1.8 V, 27 °C, VBIAS = 0.444 V y VOUT = 0.900 V, la fuente de lado alto entrega **14.967 µA post-layout RC**. La resistencia diferencial por barrido es **4.513 MΩ** y el margen mínimo de saturación referido a VDD es **290.6 mV**. Se acreditaron DRC completo, LVS, KLayout Windows y nativo, DRC/LVS del GDSII reimportado y reproducción independiente. [Matriz](MATRIZ.md) · [Criterios de prueba y reproducción](referencias/CRITERIOS.md)

## Requisito y arquitectura

La página 2, sección IV, actividad 31 pide «Generación y control de corrientes». La página 1 especifica ocho pasos de diseño y comprobación. La fila 31 admite programar la corriente mediante VBIAS externa y deja la arquitectura de polarización al diseño. [Alcance del PDF docente](<../../../../04_Documentacion/REQUISITOS_PDF.md>) · [Lectura de la página 2](referencias/PDF_pagina2.txt)

El DUT contiene un `pfet_01v8` entre VDD y la carga. VDD une fuente y nwell mediante los contactos físicos respectivos. VBIAS controla la compuerta y VOUT es el drenador. El puerto GND conecta el tap p+ fuera del pozo al sustrato de la integración. El único terminal de cuerpo del PMOS corresponde al nwell. Las fuentes de tensión, instrumentos, resistencias y condensador se conectan desde los bancos. La corriente de salida procede de VDD y la corriente estática de compuerta es despreciable en este modelo. [Esquemático](diseno/CURRENT_SOURCE.sch) · [Símbolo](diseno/CURRENT_SOURCE.sym) · [Vista del esquema](20261127T025526509781999Z_principal/CURRENT_SOURCE.svg)

El PMOS suministra corriente a una carga referida a GND, con IOUT positiva saliendo por VOUT y con margen de tensión desde VDD. El NMOS de comparación absorbe corriente de una carga conectada hacia VDD, con corriente positiva entrando por VOUT y margen desde GND. Con una pinza de tensión de VOUT a GND, Ngspice mide IOUT positiva como `i(VCLAMP)` para PMOS y `-i(VCLAMP)` para NMOS. La actividad 30 usa dos NMOS y una rama de referencia para copiar IREF. Esta actividad convierte la tensión VBIAS en una corriente suministrada por un PMOS único. El sumidero de la Etapa 20 forma parte de un seguidor y polariza su rama. [Antecedentes cotejados](referencias/PROCEDENCIA.md)

## Dimensionamiento

Se ajustó VBIAS por candidato para obtener aproximadamente 15 µA a VOUT = 0.9 V en TT. La tabla usa la frontera de saturación calculada en barridos de VOUT de 1 mV y a corriente comparable. El área es W×L de canal. [Barridos y cálculo](20261127T025119Z_longitudes_DC/longitudes_medidas.csv)

| Variante | W/L (µm/µm) | W×L (µm²) | VBIAS (V) | IOUT (µA) | 1/gds (MΩ) | Margen mínimo (mV) |
|---|---:|---:|---:|---:|---:|---:|
| NMOS comparativo | 4/1 | 4 | 0.751 | 14.953 | 0.937 | 154.1 |
| PMOS | 2/0.15 | 0.3 | 0.937 | 14.992 | 0.073 | 153.3 |
| PMOS | 4/0.5 | 2.0 | 0.613 | 14.940 | 0.773 | 219.1 |
| PMOS | 6/1 | 6 | 0.533 | 15.030 | 2.120 | 246.4 |
| PMOS elegido | 8/2 | 16 | 0.444 | 15.032 | 4.479 | 290.1 |
| PMOS | 12/3 | 36 | 0.437 | 14.961 | 6.321 | 286.8 |

Se eligió W = 8 µm, L = 2 µm, W/L = 4, un dedo y multiplicidad uno. Frente a L = 1 µm, el canal de 2 µm multiplica Rout por 2.11 y necesita unos 44 mV adicionales de margen. L = 3 µm sube Rout otro 41 % y más que duplica el área de canal, con margen parecido en el punto ajustado. Un solo canal facilita cotejar las dimensiones y la extracción. La hilera de contactos distribuye el acceso por la difusión de 8 µm. A 0.9 V, el DUT y la carga reciben aproximadamente 13.5 µW cada uno del suministro de unos 27 µW. La potencia del DUT se estima con `(VDD − VOUT)·IOUT` y el consumo de alimentación se mide con `−VDD·i(VDD)`.

## Modelo eléctrico

Para un PMOS en inversión fuerte y saturación, la aproximación de canal largo es `IOUT ≈ ½ μp Cox (W/L) (VSG − |VTP|)² (1 + λ VSD)`. La condición ideal es `VSD ≥ VSG − |VTP|`. En triodo, `IOUT ≈ μp Cox (W/L) [(VSG − |VTP|) VSD − VSD²/2]`. Aumentar W/L incrementa la corriente a la misma sobreexcitación en esta aproximación. Al bajar VBIAS aumenta VSG = VDD − VBIAS, y el PMOS suministra más corriente. Para el NMOS se usan VGS, VDS y el umbral NMOS, y una VBIAS más alta aumenta la corriente absorbida.

La modulación de longitud de canal hace que la corriente aumente con VSD en saturación. En el modelo aproximado `gds ≈ λ·IOUT` para λVSD pequeño y `gm ≈ 2 IOUT/(VSG − |VTP|)`. En el puerto, `∂IOUT/∂VOUT < 0` para esta convención PMOS, de modo que `Rout = −1/(∂IOUT/∂VOUT)`, evaluado a VBIAS y VDD fijos. El cociente estático VOUT/IOUT vale cerca de 60 kΩ en el nominal, mientras que la perturbación local mide unos 4.5 MΩ. La derivada `∂IOUT/∂VBIAS` tiene signo negativo y magnitud cercana a gm.

Ngspice reportó para el PMOS los valores internos en orientación de magnitudes que se leen en la tabla. La clasificación usa VSG interno frente al umbral y VSD interno frente a Vdsat, muestra por muestra. En el nominal pre-layout, VSG − |Vth| = 0.311 V frente a Vdsat BSIM4 = 0.290 V. Sustituir la sobreexcitación en la fórmula cuadrática de gm da 96.7 µS frente a 87.9 µS medidos. El modelo incluye efectos de movilidad, campo, resistencia interna y saturación que la aproximación agrupa o simplifica.

## Caracterización nominal y comparación a polarización común

| Magnitud | Pre | Post RC |
|---|---:|---:|
| Corriente a VOUT = 0.9 V (µA) | 15.032 | 14.967 |
| Potencia de VDD (µW) | 27.058 | 26.94 |
| Potencia aproximada del DUT (µW) | 13.529 | 13.47 |
| gm BSIM4 (µS) | 87.925 | 87.733 |
| gds BSIM4 (µS) | 0.22328 | 0.22255 |
| Rout por derivada DC (MΩ) | 4.4788 | 4.513 |
| 1/gds (MΩ) | 4.4787 | 4.4934 |
| Rout por inyección AC a 1 Hz (MΩ) | 4.4787 | 4.513 |
| dIOUT/dVBIAS DC (µS) | -87.924 | -87.351 |
| dIOUT/dVBIAS AC (µS) | -87.924 | -87.351 |
| VSG interno (V) | 1.356 | 1.3554 |
| VSD interno (V) | 0.9 | 0.89884 |
| VBS interno, convención Ngspice (mV) | -0.0009395 | -0.58836 |
| |Vth| BSIM4 (V) | 1.0452 | 1.0453 |
| Vdsat BSIM4 en el nominal (V) | 0.29009 | 0.28951 |
| VOUT máximo en saturación (V) | 1.5099 | 1.5094 |
| Headroom mínimo para saturación (V) | 0.29009 | 0.29065 |
| Variación pico a pico dentro de saturación / I nominal (%) | 5.3269 | 5.3408 |
| ZOUT con 10 fF a 1 MHz (MΩ) | 4.1361 | 4.041 |
| ZOUT con 10 fF a 100 MHz (kΩ) | 107.8 | 90.736 |
| Intervalo de VOUT dentro de ±1 % (V) | 0.0000–1.3095 | 0.0000–1.3099 |
| Intervalo de VOUT dentro de ±5 % (V) | 0.0000–1.5182 | 0.0000–1.5179 |

Los intervalos de ±1 % y ±5 % se miden alrededor de la corriente de cada modelo a VOUT = 0.9 V, con interpolación lineal en los cruces. El límite BSIM4 se calcula cuando VSD − Vdsat cruza cero. Son criterios diferentes. Cerca de VDD el PMOS pierde margen, entra en triodo y su corriente cae hacia cero. Los barridos de VOUT y VBIAS usaron 1 mV y verificaron todas las tensiones solicitadas con tolerancia de 10 nV. Se guardó además un punto de operación independiente por ajuste DC y para AC. [Curvas IOUT–VOUT](20261127T025526509781999Z_principal/corriente_vs_vout.svg) · [Curva IOUT–VBIAS](20261127T025526509781999Z_principal/corriente_vs_vbias.svg) · [Tablas y diferencias](20261127T025526509781999Z_principal/comparacion_pre_post.csv)

| VBIAS (V) | IOUT pre (µA) | IOUT post (µA) | VOUT máximo saturado post (V) | VOUT ±1 % post (V) | VOUT ±5 % post (V) |
|---:|---:|---:|---:|---:|---:|
| 0.394 | 19.747 | 19.649 | 1.4688 | 0.0000–1.2839 | 0.0000–1.4853 |
| 0.444 | 15.032 | 14.967 | 1.5094 | 0.0000–1.3099 | 0.0000–1.5179 |
| 0.494 | 10.962 | 10.921 | 1.5495 | 0.0000–1.3345 | 0.0000–1.5501 |

La inyección AC de 1 µA se linealiza alrededor de VOUT = 0.9 V. VDD y VBIAS quedan a tierra de AC. Un inductor ideal externo de 10¹⁰ H fija la conexión DC con la pinza y se resta su admitancia compleja usando la corriente medida de esa rama. El condensador externo de 10 fF queda incluido en ZOUT. Para control incremental se aplica AC = 1 V como normalización de pequeña señal en VBIAS y se fija VOUT en AC. La corriente y la fase se obtuvieron de 1 Hz a 10 GHz. [Impedancia y fase](20261127T025526509781999Z_principal/impedancia_salida.svg)

La comparación a VBIAS común da un cambio de IOUT de -0.434 % y de Rout DC de +0.765 %. La red de metal, contactos, difusión y pozo introduce caídas DC de acceso que cambian VSG, VSD y VBS internos. Sus capacitancias de referencia y acoplamiento modifican la respuesta AC y el transitorio. El punto post-layout satisface el objetivo nominal con la polarización original de 0.444 V.

## Transitorio con carga físicamente válida

La carga desde VOUT a GND es `I = VOUT/R(t)`, con R positiva en todo momento. El condensador de 10 fF está en paralelo y su corriente se mide por separado. Dos sondas ideales de 0 V en serie miden IOUT e ICLOAD. La perturbación de voltaje surge de la intersección de la carga con la curva de salida. La suma `VOUT/R(t) + ICLOAD` reproduce IOUT post con residuo máximo de 6.776e-21 A. El canal se observa mediante ID interno BSIM4. Las diferencias peores entre IOUT e ID incluyen corrientes capacitivas propias del DUT y la red extraída. [Ondas](20261127T025526509781999Z_principal/transitorio_carga.svg) · [Medidas pre](20261127T025526509781999Z_principal/pre/transitorios_medidas.csv) · [Medidas post](20261127T025526509781999Z_principal/post/transitorios_medidas.csv)

| Evento | VOUT post (V) | IOUT pre (µA) | IOUT post (µA) | Error post frente a nominal DC | Asentamiento pre/post (ns) |
|---|---:|---:|---:|---:|---:|
| inicial | 0.8980 | 15.032 | 14.967 | +0.00 % | — |
| aumentar corriente | 1.1722 | 19.631 | 19.537 | +30.54 % | 2.965 / 3.525 |
| restaurar bias | 0.8980 | 15.032 | 14.967 | +0.00 % | 3.205 / 3.806 |
| carga 45k | 0.6755 | 15.075 | 15.010 | +0.29 % | 2.190 / 2.630 |
| carga 75k | 1.1181 | 14.971 | 14.908 | -0.39 % | 3.930 / 4.670 |
| fuera cumplimiento | 1.7610 | 3.523 | 3.522 | -76.47 % | 3.750 / 4.010 |
| recuperacion | 0.8980 | 15.032 | 14.967 | +0.00 % | 4.470 / 5.230 |

Cada cambio usa una rampa de 0.2 ns. El asentamiento se cuenta desde su fin hasta la permanencia conjunta dentro de ±1 % de VOUT e IOUT respecto al final local de la meseta. Los tramos de 45 kΩ y 75 kΩ cambian VOUT dentro de saturación con variación de corriente menor de ±5 %. Con 500 kΩ la región pasa a triodo y al recuperar 60 kΩ regresa a saturación. Se usó Gear de orden máximo 2 con reltol 1e-5, abstol 1e-12 A y vntol 1e-8 V después de detectar oscilación numérica con trapezoidal. [Incidencias](INCIDENCIAS.md)

## Sensibilidad reducida

Se mantuvieron VBIAS = 0.444 V y VOUT = 0.9 V. Las esquinas FF y SS se probaron a 27 °C y 1.8 V. Cada fila modifica un factor. [PVT pre](20261127T025526509781999Z_principal/pre/pvt.csv) · [PVT post](20261127T025526509781999Z_principal/post/pvt.csv)

| Caso | T (°C) | VDD (V) | IOUT post (µA) | Rout DC post (MΩ) | Headroom post (mV) |
|---|---:|---:|---:|---:|---:|
| nominal | 27 | 1.8 | 14.967 | 4.513 | 290.6 |
| frio | -20 | 1.8 | 10.703 | 6.651 | 226.2 |
| caliente | 85 | 1.8 | 20.392 | 2.934 | 369.3 |
| vdd baja | 27 | 1.7 | 7.523 | 8.344 | 211.1 |
| vdd alta | 27 | 1.9 | 24.985 | 2.853 | 372.1 |
| ss | 27 | 1.8 | 11.747 | 5.910 | 263.4 |
| ff | 27 | 1.8 | 18.619 | 3.527 | 315.6 |

La sensibilidad de red medida por secante en 1.7–1.9 V es 87.31 µA/V a VBIAS fija. La pendiente de programación local es -87.35 µA/V. En las condiciones ensayadas con 1.7 V, 1.9 V y 85 °C la corriente sale de la ventana nominal de 10–20 µA. La referencia de polarización necesita seguimiento de VDD, proceso y temperatura si una integración requiere corriente más constante.

## Layout y verificación

Top plano CURRENT_SOURCE, puerto lógico ordenado VBIAS, VOUT, VDD y GND. Geometría dibujada en malla interna de 5 nm. Un canal de 8 × 2 µm, contactos de fuente y drenador a LI y M1, compuerta de polisilicio contactada por un extremo, un tap n+ dentro del pozo unido a VDD y un tap p+ fuera del pozo unido a GND. El contorno GDSII en µm es `(-0.85,-0.775;4.625,8.5)`, con DBU 0.001 µm y 13 pares capa/datatype con figuras. [Layout Magic](20261127T025526509781999Z_principal/fisico/CURRENT_SOURCE.mag) · [GDSII](20261127T025526509781999Z_principal/fisico/CURRENT_SOURCE.gds) · [Capas y geometría KLayout](20261127T025526509781999Z_principal/fisico/klayout.json) · [Captura KLayout Windows](20261127T025908Z_klayout_windows_final/CURRENT_SOURCE_windows.png)

Magic usó extracción `ngspice()`, con C, acoplamiento, resistencia distribuida, `cthresh 0`, `rthresh 0`, `extresist threshold 0`, `minresist 0` y `mindelay 0`. La reducción de 230 resistores dejó cuatro redes independientes, con 65 condensadores positivos de acoplamiento y referencia. Se verificaron propiedades D/G/S/B y dimensiones con la referencia de Xschem. Magic invirtió D/S en la extracción. Se mantuvo la extracción original y se intercambiaron D/S, AD/AS, PD/PS y NRD/NRS si presentes en una copia de simulación. El GDSII se reimportó en otro directorio antes del segundo DRC y LVS. Netgen usa el setup original del PDK. [Red RC y permutación](20261127T025526509781999Z_principal/fisico/conectividad_rc.json) · [DRC Magic](20261127T025526509781999Z_principal/fisico/magic.log) · [LVS Magic](20261127T025526509781999Z_principal/fisico/CURRENT_SOURCE_lvs.out) · [DRC reimportado](20261127T025526509781999Z_principal/fisico/reimportado/magic.log) · [LVS reimportado](20261127T025526509781999Z_principal/fisico/reimportado/CURRENT_SOURCE_gds_lvs.out)

## Reproducción

Los cuatro bancos editables netlistean y corren de forma independiente. Se conservaron los archivos SPICE, RAW y logs de su ejecución directa. El flujo reproducible deriva de esos bancos los ensayos detallados y carga el subcircuito verificado correspondiente. Las escrituras se hicieron en corridas fechadas. [Banco DC](diseno/CURRENT_SOURCE_DC.sch) · [Control](diseno/CURRENT_SOURCE_VBIAS.sch) · [Rout](diseno/CURRENT_SOURCE_ROUT.sch) · [Carga variable](diseno/CURRENT_SOURCE_TRAN.sch) · Ejecución directa (referencia histórica)

La ejecución independiente **20261127T025526510024878Z_reproduccion** netlisteó, simuló y regeneró el layout con su propio DRC, extracción, LVS, GDSII, KLayout y reimportación. Se cotejaron las tablas y métricas, la red reducida y los registros GDSII. La geometría coincide. Las dos extracciones RC tienen distintas huellas por diferencias en la asignación y simplificación de nodos internos. La reducción recupera los mismos puertos, dispositivo, tamaños de red y conexión D/G/S/B. Las medidas eléctricas cumplen las tolerancias fijadas antes de las corridas. SHA-256 del GDSII `41a2f98dfeff04dc2da3c294c0e3ba204e563c69615d32b1ec6b81d8f3a7e60a`. [Cotejo de reproducción](cotejo_reproduccion.csv) · [Log del cotejo](cotejo_reproduccion.log) · [Manifiesto de entradas](SHA256_ENTRADAS.txt) · [Manifiesto de la entrega](SHA256SUMS.txt) · Comandos de la corrida (referencia histórica) · Entorno (referencia histórica)

Para repetir se ejecuta `./scripts/reproducir.sh` desde la unidad. El script valida las entradas y el PDK y crea y verifica una corrida nueva. En el visor se entra por la actividad 31 y se usa la opción de reproducción con confirmación `REPRODUCIR`.

## Acceso desde circuitos

La actividad 31 está registrada en el menú de circuitos analógicos. Se comprobaron los enlaces desde la ficha, la apertura WSLg del esquema y banco DC en Xschem y del layout en Magic, y la cancelación de la reproducción cuando falta confirmación. El estado canónico queda en 25 actividades completas, una parcial y una pendiente. La huella SHA-256 de compuertas coincide con el respaldo previo. Comprobación del visor (referencia histórica) · Prueba de apertura (referencia histórica) · Huella de compuertas (referencia histórica)
