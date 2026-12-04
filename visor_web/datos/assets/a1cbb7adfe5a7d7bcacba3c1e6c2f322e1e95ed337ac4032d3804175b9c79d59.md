# AND2 compacta · transitorio pre-layout

**H-02 cerrado.** Actividad 4, página 1, §1 paso 2 del PDF. Las 17 ventanas del banco pasaron en pre-layout y en el post-layout histórico. La comparación transitoria del paso 6 también queda acreditada.

## Identidad y procedencia

Revisión `etapa1_20261123T221824Z`, top `AND2_COMPACT`, puertos ordenados `A B Z VDD GND`, W/L de cada MOS de 0.42/0.15 µm. Los cuatro MOS de la NAND gobiernan el nodo X y los dos del inversor generan Z. Los cuerpos se conectan a VDD en los PMOS y a GND en los NMOS en los netlists pre, de dispositivos y capacitivo. El netlist esquemático coincide en tarjetas MOS y parámetros con `pre_dut.inc` del DC histórico. Su SHA-256 es `6471a22652dd2d034c62ce4f402a095422fb7c913ecc83acd95d6d01e6f7ae23`. [Esquema](AND2/historico/historico_work/AND2_COMPACT.sch) · [Referencia](AND2/historico/historico_work/AND2_REFERENCE.spice) · [Extracción C](AND2/historico/historico_work/AND2_POST.spice) · [Manifiesto de origen](AND2/historico/SHA256SUMS.txt)

La búsqueda dirigida identificó 30 bancos transitorios en el árbol compacto. Todos cargan el netlist post-layout. El resultado coincide con la búsqueda previa de Etapa 24. El DC ya acreditado conserva 16/16 puntos de riel pre/post aprobados, incluidos barridos de A y B con la otra entrada fija. Los seis MOS de la referencia coinciden con los de SCHEMATIC.spice. La comparación histórica se conserva para NAND + inversor (6 MOS) frente a De Morgan (8 MOS), dos etapas por camino en ambos casos. El contraste con De Morgan es analítico. [Búsqueda](AND2/busqueda_transitorios.csv) · [DC original](AND2/historico/tabla_dc.csv) · [Informe físico de origen](AND2/historico/INFORME.md)

Se cotejaron el layout, el GDSII y los resultados históricos de DRC, LVS y KLayout mediante el manifiesto de la revisión. El DRC guardado tiene cero violaciones y el LVS guardado confirma coincidencia única. [Layout](AND2/historico/historico_work/AND2_COMPACT.mag) · [GDSII](AND2/historico/historico_work/AND2_COMPACT.gds) · [DRC](AND2/historico/historico_work/magic.log) · [LVS](AND2/historico/historico_work/AND2_lvs.out) · [KLayout](AND2/historico/historico_work/klayout_actual.json)

## Condiciones y criterios

Ngspice 47, SKY130A TT, 1.8 V, 27 °C y carga externa de 10 fF. Se mantuvieron las tarjetas PWL, con flancos de 0.1 ns, y `.tran 0.02n 340n`. El banco nuevo carga la referencia esquemática. Ambos observan Z a 15, 35, …, 335 ns. El análisis cotejó las 17 lecturas interpoladas con los logs y verificó toda la ventana de −5 a +4 ns respecto de cada muestra. LOW debe estar entre −0.018 y 0.54 V, HIGH entre 1.26 y 1.818 V. AC queda fuera del ensayo lógico. [Banco pre](AND2/PRE_tt_27.spice) · [Banco post histórico](AND2/historico/historico_work/POST_tt_27.spice) · [Log pre](AND2/ngspice.log) · [Log post](AND2/historico/historico_work/POST_tt_27.log)

## Resultados

| A | B | Z esperado | Pre y post |
|---:|---:|---:|---|
| 0 | 0 | 0 | Cumple |
| 0 | 1 | 0 | Cumple |
| 1 | 0 | 0 | Cumple |
| 1 | 1 | 1 | Cumple |

| Fase | Ventanas | LOW máximo (V) | HIGH mínimo (V) | Retardo 50 % (ps) | Flanco 20–80 % (ps) | Extremos en transiciones (V) | Cruces adicionales de 0.9 V |
|---|---:|---:|---:|---:|---:|---:|---:|
| pre | 17/17 | 2.2028476e-07 | 1.79999987 | 104.047–191.775 | 68.542–181.710 | -0.0278036 a 1.8245919 | 0 |
| post | 17/17 | 1.9301396e-07 | 1.79999989 | 108.308–199.101 | 72.477–190.251 | -0.0298017 a 1.8252466 | 0 |

| Evento (ns) | AB | Z | Retardo pre (ps) | Retardo post (ps) | Δ (ps) | Flanco pre (ps) | Flanco post (ps) | Δ (ps) |
|---:|---|---|---:|---:|---:|---:|---:|---:|
| 120 | 00 → 11 | 0 → 1 | 191.775 | 199.101 | 7.327 | 181.569 | 190.251 | 8.682 |
| 140 | 11 → 01 | 1 → 0 | 123.231 | 128.660 | 5.429 | 70.699 | 74.894 | 4.195 |
| 220 | 01 → 11 | 0 → 1 | 180.317 | 188.389 | 8.072 | 181.645 | 189.960 | 8.315 |
| 240 | 11 → 10 | 1 → 0 | 137.393 | 140.935 | 3.542 | 71.738 | 74.440 | 2.702 |
| 280 | 10 → 11 | 0 → 1 | 183.948 | 191.056 | 7.108 | 181.710 | 189.833 | 8.123 |
| 320 | 11 → 00 | 1 → 0 | 104.047 | 108.308 | 4.262 | 68.542 | 72.477 | 3.935 |

El retardo se mide desde el cruce de 0.9 V de la entrada activa, común para cambios simultáneos, hasta el primer cruce válido de Z. El flanco mide 0.36 ↔ 1.44 V. En cada intervalo de 19 ns después del inicio del estímulo se midieron cruces adicionales y, si la salida debía conservar su estado, el tiempo en el lado incorrecto de 0.9 V. Ese tiempo fue cero en todos los eventos observados. Hubo sobreimpulsos analógicos durante las transiciones, registrados en la tabla y en los acercamientos. Los límites de la prueba de nivel se aplican a las ventanas asentadas. [Muestras](AND2/estados_asentados.csv) · [Comparación por evento](AND2/comparacion_transiciones.csv) · [Acercamientos](AND2/transiciones.svg)

[Gráfica pre/post](AND2/formas_pre_post.svg) · [Datos pre](AND2/AND2_pre_waveforms.txt) · [Datos post históricos](AND2/historico/historico_work/AND2_waveforms.txt)
