# Etapa 15 · Flip-Flop D maestro-esclavo SKY130A

**COMPLETA · Actividad 18.** Pasaron los nueve flancos activos y sus ventanas de retención pre y post-layout RC. Se caracterizaron 178 puntos temporales por modelo. Magic obtuvo DRC=0, Netgen encontró coincidencia única para el Flip-Flop integrado y KLayout confirmó seis puertos y 66 MOS. La reproducción independiente repitió las pruebas funcionales y temporales y la verificación física. [Matriz](MATRIZ.md) · Incidencias (referencia histórica)

## Requisitos y diseño

La p. 1, §2.III del PDF oficial exige arquitectura maestro-esclavo y disparo por flanco para la actividad 18. Su §1 establece el flujo de ocho pasos. La p. 2 correspondía a circuitos analógicos. Ambas páginas fueron legibles y no fijan tiempos máximos para la actividad 18. Se aplicaron el flanco ascendente, TT, 1.8 V, 27 °C y 10 fF en cada salida externa, según el encargo. La búsqueda por nombre y contenido en `.xschem`, `magic_practicas`, `projects` y `documentacion_sky130` no encontró un Flip-Flop D propio reutilizable. La biblioteca PDK dispone de una celda estándar DFF. Se integraron las celdas verificadas del proyecto para acreditar la arquitectura requerida. [Requisitos y huella del PDF](referencias/PDF_actividad18.md) · PDF oficial (referencia histórica)

La celda `DFF_MS` tiene los puertos **D, CLK, Q, Qbar, VDD y GND**. Dos instancias de `LATCH_D` encapsulan dos AND2, una INV y el Latch SR NOR de la Etapa 14. Cada latch genera `S = EN AND D` y `R = EN AND NOT(D)`. El maestro recibe D externo, y su salida QM llega al esclavo. El esclavo aporta Q y Qbar. VDD y GND son comunes a las etapas. Se cotejaron los manifiestos de las etapas 13 y 14, incluido el netlist final del latch. La revisión conservada de INV y AND2 coincide por bytes con las geometrías verificadas y se reutilizó sin editar. [Esquemático superior](diseno/DFF_MS.sch) · [Símbolo](diseno/DFF_MS.sym) · [Latch D](diseno/LATCH_D.sch) · [Verificación Etapa 14](referencias/verificacion_etapa14.log) · [Cotejo de las copias](referencias/reutilizacion.log) · [Cuerpos de LATCH_SR](referencias/cuerpos_latch_sr.log)

### Reloj y race-through

La comparación usa la variante `DFF_DIRECT`, con CLK en el esclavo e INV(CLK) en el maestro. La diferencia de retardo produce una ventana de habilitación simultánea alrededor de la subida. Se observó un máximo de 62.45 ps por encima de 0.54 V y de 35.02 ps por encima de 0.90 V con PWL de 100 ps. Las secuencias nominales y los ensayos dentro de los márgenes dieron captura correcta también en esa variante. Para evitar depender de ese solape, el circuito entregado genera `DLY6` con seis inversores y usa las ecuaciones siguientes.

```text
EN_M = NOT(CLK OR DLY6)
EN_S = CLK AND DLY6
```

En fase LOW abre el maestro. En fase HIGH abre el esclavo. Durante la transición, el flanco directo inicia el cierre y la réplica retardada habilita la otra etapa. Con flancos de 100 ps y umbral de 0.54 V, la separación mínima cierre→apertura en subida/bajada fue **0.193/0.149 ns pre** y **1.139/1.201 ns post**. En los mandos efectivos se usó el mayor voltaje de S y R de cada latch. La variante directa tuvo hasta 43.29 ps de solape efectivo en la subida. En la revisión final, el intervalo cierre→apertura fue de al menos 0.205/0.193 ns pre y 1.316/1.482 ns post para subida/bajada. Con flancos de CLK de 500 ps la separación de las habilitaciones fue **0.171/0.144 ns pre** y **1.121/1.217 ns post**. Los 16 casos de 500 ps por arquitectura conservaron el valor en el flanco especificado y lo recuperaron en el siguiente flanco activo. Con 100 ps se ensayaron 56 casos por modelo, con desplazamientos del dato de −0.30 a +2 ns, en ambas direcciones y ante ambos flancos. Los 28 casos alrededor de la bajada retuvieron Q y Qbar. Todos los ensayos con separación positiva desde +50 ps en la subida retuvieron el estado previsto. Las transiciones de dato anteriores al flanco son ensayos de la apertura temporal y pueden capturarse según su posición y la respuesta interna del maestro. [Fases](20261124T164654Z_principal/fases_pre_post.svg) · Separación en S/R (referencia histórica) · Reloj de 500 ps (referencia histórica) · [Race pre](20261124T164654Z_principal/pre/race.csv) · [Race post](20261124T164654Z_principal/post/race.csv)

## Función y temporización

El banco principal usa un reloj PWL con nueve subidas separadas por 20 ns y fases nominales de 10 ns. Los flancos PWL de D y CLK duran 100 ps de extremo a extremo. El paso máximo es 5 ps, con `reltol=1e-5`, `abstol=1e-13` y `vntol=1e-7`. Se clasifican niveles LOW ≤ 0.54 V y HIGH ≥ 1.26 V y se interpolan cruces a 0.90 V. Para cada cambio requerido se exige un cruce de Q y uno de Qbar en la dirección prevista entre la subida de CLK y la fecha límite de 5 ns, sin cruces extra durante el resto del ciclo. Desde ese límite se comprueba el par complementario en todas las muestras hasta el siguiente ciclo, incluyendo el flanco descendente. Si la captura conserva el bit previo, se exige cero cruces. [Banco Xschem](diseno/TB_DFF_MS.sch) · [Generador de bancos](scripts/bench.py) · [Criterios de evaluación](scripts/evaluate.py) · [Ondas pre](20261124T164654Z_principal/pre/functional/ondas.tsv.gz) · [Ondas post](20261124T164654Z_principal/post/functional/ondas.tsv.gz)

La secuencia capturada fue **0, 1, 0, 1, 0, 1, 0, 1, 1** en los dos modelos. D alterna durante HIGH y durante LOW. QM solo cambia de estado durante LOW en la secuencia nominal, y Q/Qbar mantienen el estado salvo después de las subidas que cambian el bit. Se incluyó una transición de D a +40 ps respecto a la bajada de 90 ns y periodos de retención en ambos estados. Los nueve flancos y las nueve ventanas HIGH/LOW pasaron pre y post-layout. [Ondas de secuencia](20261124T164654Z_principal/transitorio_pre_post.svg) · [Eventos pre](20261124T164654Z_principal/pre/captura.csv) · Verificación post (referencia histórica)

El banco DC comprobó por separado las cuatro combinaciones estáticas D/CLK. Con CLK bajo, QM siguió D y las dos entradas del SR esclavo quedaron bajas. Con CLK alto, S y R del maestro quedaron bajas y el esclavo siguió el estado que resolvió el punto de operación del maestro. El análisis DC se realizó sin imponer condiciones iniciales en los lazos. DC pre (referencia histórica) · DC post (referencia histórica)

La simulación empezó con CLK=0 y D=0 en el punto de operación de Ngspice. No se impuso un estado inicial mediante `.ic`, `.nodeset` o UIC. El esclavo dio `Q/Qbar=0/1` pre y `1/0` post. El primer flanco ascendente estableció `0/1` en ambos modelos y los ciclos posteriores confirmaron recuperación para ambos datos. Cualquiera de los dos estados es admisible antes de un flanco válido. [Arranque](20261124T164654Z_principal/arranque_pre_post.svg)

| Métrica nominal en ns | Pre-layout | Post-layout RC | Diferencia aproximada |
|---|---:|---:|---:|
| CLK↑ → Q↑, cuatro eventos | 0.7544 | 3.5276 | +2.7732 |
| CLK↑ → Q↓, tres eventos | 0.4153 | 1.9941 | +1.5788 |
| CLK↑ → Qbar↓, cuatro eventos | 0.4151 | 2.0365 | +1.6214 |
| CLK↑ → Qbar↑, tres eventos | 0.7547 | 3.5745 | +2.8199 |
| Asentamiento de ambas salidas tras una captura con cambio | 0.898 | 4.086–4.161 | hasta +3.262 |
| CLK↑ → S del esclavo para capturar 1 | 0.3343 | 1.7010 | +1.3667 |
| CLK↑ → R del esclavo para capturar 0 | 0.3345 | 1.6813 | +1.3468 |
| D↑ → QM↑ durante CLK LOW | 0.219–0.220 | 1.287–1.292 | cerca de +1.07 |
| D↓ → QM↓ con maestro abierto | 0.151 | 0.543 | +0.392 |
| D↓ → QM↓ para D a +40 ps de CLK↓ | 0.359 | 2.144 | +1.785 |

La ruta más lenta carga una salida mediante dos PMOS en serie. El ruteo de M3/M4 añade capacitancia distribuida en reloj, habilitaciones y salidas. La extracción suma aproximadamente 31.36 fF en los segmentos de Q y 34.49 fF en los de Qbar contando cada capacitancia incidente, incluidas las de acoplamiento. Las cargas externas de 10 fF se agregan por separado. El modelo de layout también incorpora áreas y perímetros de juntura extraídos. La suma de capacitancias incidentes describe el modelo extraído y depende de la conmutación en los nodos acoplados para el cálculo del retardo. El esquema de reloj añade aproximadamente 0.257 ns pre a CLK→Q frente a la inversión directa. El mayor apartamiento de un riel a partir de 5 ns del flanco fue 18.1 mV pre y 216.6 mV post; el máximo post aparece en la cola de asentamiento de Qbar. No hubo cruces lógicos espurios en Q ni Qbar. S y R del maestro compartieron brevemente la zona sobre 0.54 V al conmutar D, hasta 25.9 ps pre y 74.7 ps post. No coincidieron por encima de 0.9 V en la secuencia definitiva. [Detalle de captura](20261124T164654Z_principal/flanco_pre_post.svg) · Excursiones (referencia histórica) · Pulsos internos (referencia histórica)

### Barridos de setup, hold y pulsos

Se usaron cambios aislados en ambos sentidos, con una captura anterior que establece el estado opuesto al bit bajo prueba. El setup se mide entre el punto medio de D y CLK↑, el hold entre CLK↑ y el siguiente cruce de D. Los pulsos HIGH y LOW se miden de cruce a cruce del reloj por 0.90 V. La prueba exige un cruce por salida en los 5 ns siguientes al flanco activo, el par complementario asentado y ausencia de cruces adicionales hasta 64.95 ns. Se ensayaron −1 a 3 ns en setup, −1 a 2 ns en hold y 0.15 a 8 ns en los pulsos. Los 178 casos por modelo abarcan 50 puntos de setup, 48 de hold y 40 para cada nivel de pulso. Cada intervalo muestra el último punto fallido seguido del primer punto válido de la serie creciente, en ns.

| Medida | Bit capturado | Pre-layout fallo → pasa | Post-layout fallo → pasa |
|---|---:|---:|---:|
| Setup | 0 | 0.050 → 0.075 | 0.300 → 0.400 |
| Setup | 1 | 0.025 → 0.050 | 0.400 → 0.500 |
| Hold | 0 | −0.050 → −0.025 | −0.500 → −0.400 |
| Hold | 1 | −0.075 → −0.050 | −0.400 → −0.300 |
| Pulso HIGH | 0 | 0.30 → 0.40 | 2.00 → 2.50 |
| Pulso HIGH | 1 | 0.30 → 0.40 | 2.00 → 2.50 |
| Pulso LOW | 0 | 0.30 → 0.40 | 2.00 → 2.50 |
| Pulso LOW | 1 | 0.30 → 0.40 | 2.00 → 2.50 |

El hold negativo corresponde a cambios de D que todavía preservan la captura al ocurrir un poco antes de CLK↑ en esta topología y condiciones. La ruta entre el dato y el latch y el cierre del maestro determinan ese comportamiento. Los intervalos miden la resolución de los barridos y el criterio de captura aplicado a TT nominal. No constituyen límites garantizados a otras esquinas, cargas, flancos o condiciones de alimentación. La p. 1 del PDF no fija límites numéricos. [Barrido pre-layout](20261124T164654Z_principal/pre/barridos.csv) · [Barrido post-layout](20261124T164654Z_principal/post/barridos.csv) · [Comparación de márgenes](20261124T164654Z_principal/comparacion_barridos.csv) · [Comparación temporal por flanco](20261124T164654Z_principal/comparacion_temporal.csv)

## Layout, extracción, LVS y KLayout

El layout jerárquico ocupa **139.880 × 38.475 µm** en su envolvente. Las geometrías originales quedan en subceldas. En la celda superior, los seis pines están en M3 y el ruteo usa columnas M3 y pistas M4. Magic ejecutó `drc(full)` sobre INV, NOR2_COMPACT, AND2_COMPACT, LATCH_SR, LATCH_D y la totalidad de DFF_MS, con cero violaciones en las seis celdas. La extracción jerárquica para LVS usa `ext2spice lvs`, con parásitos excluidos. La segunda extracción aplana DFF_MS, usa `extract do capacitance/coupling/resistance`, `extresist all` y umbrales R/C de 0. Este modelo contiene **66 MOS, 532 R, 409 C** y recupera las **37 redes DC** de la extracción jerárquica al colapsar R. Se verificaron los 33 cuerpos PMOS a VDD y los 33 NMOS a GND y se cotejaron los terminales después del colapso. [Layout](20261124T164654Z_principal/fisico/DFF_MS.mag) · [DRC](20261124T164654Z_principal/fisico/drc.log) · [Extracción de dispositivos](20261124T164654Z_principal/fisico/DFF_MS_lvs.spice) · [Extracción RC](20261124T164654Z_principal/fisico/DFF_MS_RC.spice) · [Cotejo de cuerpos](20261124T164654Z_principal/fisico/conectividad_rc.json)

Netgen comparó la referencia generada por Xschem con la extracción de Magic y el setup `sky130A_setup.tcl`. Netgen expandió las instancias `INV` e `inver` de ambas referencias para resolver la diferencia de nombres. La comparación mostró coincidencia única de DFF_MS, incluidas las dos instancias LATCH_D y los seis puertos equivalentes, sin discrepancias de propiedades reportadas. [Netlist de Xschem](20261124T164654Z_principal/DFF_MS.spice) · [LVS integrado](20261124T164654Z_principal/DFF_MS_lvs.out)

KLayout 0.30.12 inspeccionó el GDSII en modo visor sin cargar preferencias. Confirmó una única celda superior `DFF_MS`, seis etiquetas sobre sus puertos, los dos latches D, seis inversores y las dos compuertas de reloj. El recuento de polígonos de canal llegó a 66 MOS y el de taps a 18 en nwell y 18 de sustrato. Se cotejó por XOR geométrico la reutilización de LATCH_SR, NOR2_COMPACT, INV y AND2_COMPACT contra sus GDSII verificados. El SHA-256 del GDSII principal es `c264b304079929770e435413e17f2816ea7c1c59a3cede2f7c44650cf0ff7f8a`. [GDSII](20261124T164654Z_principal/fisico/DFF_MS.gds) · [Inventario KLayout](20261124T164654Z_principal/fisico/DFF_MS_klayout_principal.json) · [Captura](20261124T164654Z_principal/fisico/DFF_MS_klayout_principal.png)

## Reproducción y procedencia

Xschem 3.4.8RC, Ngspice 47, Magic 8.3.681, Netgen 1.5.323 y open_pdks 1.0.607, commit `1fa8856ba7699464219b3c76b5345153ae191149`. Todas las etapas usan `PDK_ROOT=/usr/local/share/pdk` y `PDK=sky130A`. Se comprobaron las huellas del PDF, de las dependencias reutilizadas y de sus copias de respaldo, y se registraron los 170 archivos de modelo accesibles desde TT. Los bancos, datos de entrada, códigos y ondas están en los directorios fechados. Versiones y PDK (referencia histórica) · [Modelos TT](referencias/SHA256_MODELOS_TT.txt) · [Manifiesto original](referencias/SHA256_ORIGINALES.txt) · Respaldo verificado (referencia histórica)

Desde la carpeta de la etapa, `bash scripts/reproduce.sh` ejecuta el flujo en una nueva carpeta fechada. `bash scripts/klayout.sh RUTA_DE_CORRIDA inspeccion` ejecuta la macro de KLayout desde WSL con interoperabilidad de Windows. `python3 -B scripts/compare.py PRINCIPAL REPRODUCCION` coteja las corridas. El flujo guarda las salidas junto a los bancos probados y genera SPICE desde el esquemático antes de extraer el layout. [Guion de reproducción](scripts/reproduce.sh)

La reproducción independiente generó nuevamente la referencia de Xschem, los puntos de operación, los transitorios, el layout, DRC, las extracciones, el LVS y el GDSII. Coincidieron las clasificaciones de los 178 puntos por modelo y los 56 casos de race-through. La diferencia máxima de los tiempos post-layout tras la primera captura fue de 0.00014 ps. En Q y Qbar, la mayor diferencia en la onda funcional a partir de 25 ns fue 0.524 µV. La topología RC coincidió y la diferencia máxima de capacitancia fue 0.00001 fF por par de nodos. Los GDSII coinciden al excluir los registros de fecha de biblioteca y estructura. El GDSII de la reproducción tiene SHA-256 `7d700e9e76dba90c93bec57187b42a4ada460f09785b1e5a0df168051622f141`. [Cotejo](cotejo_reproduccion.json) · LVS independiente (referencia histórica) · Inventario independiente (referencia histórica) · Validación de cierre (referencia histórica) · [Manifiesto de entrega](SHA256SUMS.txt)
