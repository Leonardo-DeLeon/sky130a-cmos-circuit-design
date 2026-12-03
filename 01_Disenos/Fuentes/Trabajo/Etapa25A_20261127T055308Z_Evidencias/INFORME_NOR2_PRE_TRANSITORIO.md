# NOR2 compacta · transitorio pre-layout

**H-01 cerrado.** Actividad 3, página 1, §1 paso 2 del PDF. Las 17 ventanas del banco pasaron en pre-layout y en el post-layout histórico. La comparación transitoria del paso 6 también queda acreditada.

## Identidad y procedencia

Revisión `etapa1_20261123T221824Z`, top `NOR2_COMPACT`, puertos ordenados `A B Z VDD GND`, W/L de cada MOS de 0.42/0.15 µm. La topología tiene dos PMOS en serie y dos NMOS en paralelo. Los cuerpos se conectan a VDD en los PMOS y a GND en los NMOS en los netlists pre, de dispositivos y capacitivo. El netlist esquemático coincide en tarjetas MOS y parámetros con `pre_dut.inc` del DC histórico. Su SHA-256 es `d1e91f8c7cafacc487d54a879454dc3fe3aaa4137d46a46cb35e87f041f96478`. [Esquema](NOR2/historico/historico_work/NOR2_COMPACT.sch) · [Referencia](NOR2/historico/historico_work/NOR2_REFERENCE.spice) · [Extracción C](NOR2/historico/historico_work/NOR2_POST.spice) · [Manifiesto de origen](NOR2/historico/SHA256SUMS.txt)

La búsqueda dirigida identificó 30 bancos transitorios en el árbol compacto. Todos cargan el netlist post-layout. El resultado coincide con la búsqueda previa de Etapa 24. El DC ya acreditado conserva 16/16 puntos de riel pre/post aprobados, incluidos barridos de A y B con la otra entrada fija. El banco pre conserva la declaración global VDD del esquema y del post original. [Búsqueda](NOR2/busqueda_transitorios.csv) · [DC original](NOR2/historico/tabla_dc.csv) · [Informe físico de origen](NOR2/historico/INFORME.md)

Se cotejaron el layout, el GDSII y los resultados históricos de DRC, LVS y KLayout mediante el manifiesto de la revisión. El DRC guardado tiene cero violaciones y el LVS guardado confirma coincidencia única. [Layout](NOR2/historico/historico_work/NOR2_COMPACT.mag) · [GDSII](NOR2/historico/historico_work/NOR2_COMPACT.gds) · [DRC](NOR2/historico/historico_work/magic.log) · [LVS](NOR2/historico/historico_work/NOR2_lvs.out) · [KLayout](NOR2/historico/historico_work/klayout_actual.json)

## Condiciones y criterios

Ngspice 47, SKY130A TT, 1.8 V, 27 °C y carga externa de 10 fF. Se mantuvieron las tarjetas PWL, con flancos de 0.1 ns, y `.tran 0.02n 340n`. El banco nuevo carga la referencia esquemática. Ambos observan Z a 15, 35, …, 335 ns. El análisis cotejó las 17 lecturas interpoladas con los logs y verificó toda la ventana de −5 a +4 ns respecto de cada muestra. LOW debe estar entre −0.018 y 0.54 V, HIGH entre 1.26 y 1.818 V. AC queda fuera del ensayo lógico. [Banco pre](NOR2/PRE_tt_27.spice) · [Banco post histórico](NOR2/historico/historico_work/POST_tt_27.spice) · [Log pre](NOR2/ngspice.log) · [Log post](NOR2/historico/historico_work/POST_tt_27.log)

## Resultados

| A | B | Z esperado | Pre y post |
|---:|---:|---:|---|
| 0 | 0 | 1 | Cumple |
| 0 | 1 | 0 | Cumple |
| 1 | 0 | 0 | Cumple |
| 1 | 1 | 0 | Cumple |

| Fase | Ventanas | LOW máximo (V) | HIGH mínimo (V) | Retardo 50 % (ps) | Flanco 20–80 % (ps) | Extremos en transiciones (V) | Cruces adicionales de 0.9 V |
|---|---:|---:|---:|---:|---:|---:|---:|
| pre | 17/17 | 5.5732834e-06 | 1.79999992 | 51.796–321.545 | 40.348–380.870 | -0.0403275 a 1.8328594 | 0 |
| post | 17/17 | 5.9679223e-06 | 1.79999993 | 52.370–326.347 | 40.619–386.097 | -0.0433307 a 1.8341922 | 0 |

| Evento (ns) | AB | Z | Retardo pre (ps) | Retardo post (ps) | Δ (ps) | Flanco pre (ps) | Flanco post (ps) | Δ (ps) |
|---:|---|---|---:|---:|---:|---:|---:|---:|
| 40 | 00 → 01 | 1 → 0 | 78.535 | 79.558 | 1.023 | 70.662 | 71.358 | 0.695 |
| 60 | 01 → 00 | 0 → 1 | 298.206 | 302.623 | 4.417 | 380.816 | 386.014 | 5.198 |
| 80 | 00 → 10 | 1 → 0 | 82.163 | 83.035 | 0.871 | 73.649 | 74.795 | 1.146 |
| 100 | 10 → 00 | 0 → 1 | 312.771 | 316.764 | 3.993 | 380.870 | 386.006 | 5.135 |
| 120 | 00 → 11 | 1 → 0 | 51.796 | 52.370 | 0.574 | 40.348 | 40.619 | 0.271 |
| 320 | 11 → 00 | 0 → 1 | 321.545 | 326.347 | 4.802 | 380.733 | 386.097 | 5.364 |

El retardo se mide desde el cruce de 0.9 V de la entrada activa, común para cambios simultáneos, hasta el primer cruce válido de Z. El flanco mide 0.36 ↔ 1.44 V. En cada intervalo de 19 ns después del inicio del estímulo se midieron cruces adicionales y, si la salida debía conservar su estado, el tiempo en el lado incorrecto de 0.9 V. Ese tiempo fue cero en todos los eventos observados. Hubo sobreimpulsos analógicos durante las transiciones, registrados en la tabla y en los acercamientos. Los límites de la prueba de nivel se aplican a las ventanas asentadas. [Muestras](NOR2/estados_asentados.csv) · [Comparación por evento](NOR2/comparacion_transiciones.csv) · [Acercamientos](NOR2/transiciones.svg)

[Gráfica pre/post](NOR2/formas_pre_post.svg) · [Datos pre](NOR2/NOR2_pre_waveforms.txt) · [Datos post históricos](NOR2/historico/historico_work/NOR2_waveforms.txt)
