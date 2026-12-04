# Etapa 17 · Contador binario síncrono de cuatro bits

**COMPLETA · Actividad 20.** La revisión implementa un contador CMOS ascendente módulo 16 con cuatro JK de la Etapa 16. Las 46 capturas nominales verificadas pasaron en ambos modelos e incluyen dos vueltas completas. La revisión de entrega usa 26 ns de periodo a TT, 1.8 V y 27 °C. DRC obtuvo cero violaciones y LVS una coincidencia única. KLayout comprobó ocho puertos, 394 canales MOS y la geometría de las celdas reutilizadas. [Matriz del PDF](MATRIZ.md) · [Requisitos y procedencia](referencias/PROCEDENCIA.md)

[Esquemático](diseno/CONTADOR4.sch) · [Símbolo](diseno/CONTADOR4.sym) · [Banco Xschem](diseno/TB_CONTADOR4.sch) · [Layout Magic](20261126T212356Z_principal/fisico/CONTADOR4.mag) · [GDSII](20261126T212356Z_principal/fisico/CONTADOR4.gds) · [Tabla de conteo](20261126T212356Z_principal/tabla_conteo.csv)

## Arquitectura

La interfaz tiene `CLK, RST, Q0, Q1, Q2, Q3, VDD, GND`. Q0 es el LSB y Q3 el MSB. Las cuatro entradas de reloj comparten CLK. Cada JK sigue capturando en el flanco ascendente mediante el DFF maestro-esclavo y la cadena de seis inversores que genera dos fases internas sin solape. Qbar alimenta la realimentación interna de cada JK y queda como red privada. [Referencia netlist de Xschem](20261126T212356Z_principal/CONTADOR4.spice)

| Bit | Conmutación Ti | Ji | Ki |
|---:|---|---|---|
| 0 | 1 | NRST | VDD |
| 1 | Q0 | NRST AND Q0 | RST OR Q0 |
| 2 | Q0 AND Q1 | NRST AND T2 | RST OR T2 |
| 3 | T2 AND Q2 | NRST AND T3 | RST OR T3 |

NRST es la salida del inversor de RST. El RESET síncrono activo en HIGH fuerza J=0 y K=1 en las cuatro instancias. Integrarlo en la excitación conserva íntegros los JK y habilita un arranque reproducible con una interfaz de ocho puertos. Cinco AND2, tres OR2 y un inversor aportan 50 MOS adicionales a los 344 de los JK. [Comparación de copias y manifiestos](referencias/reutilizacion.log)

## Pruebas funcionales

Los bancos usan la biblioteca TT completa de SKY130A, 1.8 V, 27 °C, flancos PWL de 100 ps y 10 fF en cada Q. Los nodos internos y los Qbar conservan sus cargas de circuito y, en post-layout, sus parásitos. La secuencia nominal se mide con paso máximo de 50 ps. Las comprobaciones usan 0.90 V para contar cruces y las bandas de 0.54/1.26 V para niveles y retención. Se exige asentamiento en 10 ns. El primer flanco registra el estado observado. Desde el segundo RESET se verifica el estado y la retención. Los 45 flancos restantes comprueban además el número y sentido de cruces de Q y Qbar. [Banco pre-layout](20261126T212356Z_principal/pre/nominal/TB.spice) · [Banco RC](20261126T212356Z_principal/post/nominal/TB.spice) · [Secuencia comparada](20261126T212356Z_principal/secuencia_comparada.csv)

Se verificaron las 32 capturas de las dos vueltas, RESET desde `0001` en LOW y desde `1001` con CLK detenido en HIGH, y reanudación tras liberar RESET. El tramo detenido agrega 40 ns al HIGH y 55 ns al intervalo LOW del ensayo. Los cambios de RST durante esas ventanas se manifiestan en el siguiente flanco ascendente. Las salidas mantuvieron sus bandas entre capturas, incluso en las bajadas de CLK. [Gráfica pre-layout](20261126T212356Z_principal/pre/secuencia_pre.svg) · [Gráfica post-layout](20261126T212356Z_principal/post/secuencia_post.svg) · [Ondas RAW pre](20261126T212356Z_principal/pre/nominal/ondas.raw) · [Ondas RAW post](20261126T212356Z_principal/post/nominal/ondas.raw)

Los puntos `.op` recorren las cuatro combinaciones de CLK y RST, con fases, excitación y niveles por bit. Se constató polarización indeterminada en Q/Qbar cerca de 0.815 V tanto en la secuencia nominal pre-layout al tiempo cero como en el arranque post-layout con RST inicialmente inactivo. Con alimentación fija se asertó RST 8 ns antes del primer flanco. Con la rampa VDD de 5 ns se mantuvo RST activo desde el inicio. En estos ensayos, sin `.ic`, `.nodeset` ni UIC, se observó `0000/1111` (Q/Qbar) tras la primera captura y se confirmó tras la segunda. La inicialización del banco reserva dos capturas y libera RST en LOW. [Polarización pre](20261126T212356Z_principal/pre/dc/polarizacion.csv) · [Polarización post](20261126T212356Z_principal/post/dc/polarizacion.csv) · [Arranque fijo RC](20261126T212356Z_principal/post/arranque_fijo/estado_inicial.csv) · [Arranque por rampa RC](20261126T212356Z_principal/post/arranque_rampa/estado_inicial.csv) · [Comparación de arranque](20261126T212356Z_principal/arranque_pre_post.svg)

### Códigos durante el asentamiento

Los códigos aparecen al ordenar los cruces de cada Q a 0.90 V. Las secuencias de la tabla corresponden a la primera vuelta y cada bit que debía cambiar cruzó una vez. El verificador también detectó cruces adicionales en el barrido del pulso, aunque el código final coincidiera. [Registro pre](20261126T212356Z_principal/pre/nominal/codigos_transitorios.csv) · [Registro post](20261126T212356Z_principal/post/nominal/codigos_transitorios.csv) · [Acarreo](20261126T212356Z_principal/acarreos_pre_post.svg) · [Desbordamiento](20261126T212356Z_principal/desbordamiento_pre_post.svg)

| Transición | Códigos intermedios pre y post RC | Separación de cruces RC | Asentamiento RC |
|---|---|---:|---:|
| 0011 → 0100 | 0001, 0000 | 2.993 ns | 6.425 ns |
| 0111 → 1000 | 0101, 0001, 0000 | 2.050 ns | 5.136 ns |
| 1111 → 0000 | 0111, 0101, 0001 | 0.234 ns | 2.636 ns |

## Caracterización temporal

| Medida | Pre-layout | Post-layout RC |
|---|---:|---:|
| CLK↑ → Q0, subida / bajada, máximo | 0.788 / 0.434 ns | 5.522 / 2.396 ns |
| CLK↑ → Q1, subida / bajada, máximo | 0.738 / 0.425 ns | 5.212 / 2.278 ns |
| CLK↑ → Q2, subida / bajada, máximo | 0.738 / 0.425 ns | 5.271 / 2.287 ns |
| CLK↑ → Q3, subida / bajada, máximo | 0.712 / 0.420 ns | 4.325 / 2.141 ns |
| Asentamiento máximo por salida, Q0 / Q1 / Q2 / Q3 | 0.993 / 0.909 / 0.909 / 0.868 ns | 6.939 / 6.363 / 6.425 / 5.136 ns |
| Asentamiento máximo de Q0–Q3 | 0.993 ns | 6.939 ns |
| Separación máxima de cruces de varios bits | 0.314 ns | 2.993 ns |
| Rutas observadas Q/T → T/J/K | 0.024–0.324 ns | 0.183–1.230 ns |
| Realimentación Qbar → D_JK con J=K=1 estables | 0.162–0.187 ns | 0.536–0.714 ns |
| Retardo RST → NRST/J/K en cambios observados | 0.041–0.122 ns | 0.205–1.076 ns |
| Estabilidad mínima J/K previa a CLK local | 7.878 ns | 6.924 ns |
| Estabilidad mínima J/K posterior a CLK local | 0.540 ns | 2.725 ns |
| Desde cierre de maestro hasta primer cambio J/K, mínimo | 0.491 ns | 2.532 ns |
| Estabilidad mínima de D_JK previa / posterior a CLK local | 7.772 / 0.555 ns | 6.228 / 2.599 ns |
| Separación EN_M/EN_S por subida / bajada, mínima | 0.193 / 0.149 ns | 1.143 / 1.203 ns |
| Separación S/R de ambos latches por subida / bajada, mínima | 0.204 / 0.191 ns | 1.317 / 1.478 ns |
| Skew máximo de CLK entre cuatro receptores | 0 ps | ≈0.05 ps |

Las ventanas efectivas de setup y hold son los tiempos desde el último cruce anterior y hasta el primer cruce posterior a CLK local. Las tablas incluyen también la referencia al cierre del maestro y los cruces de D_JK. La medida de CLK local usa la puerta NMOS del primer inversor de la cadena de fases de cada JK y cruces interpolados. El modelo RC predice alrededor de 0.8 ps por rama con fuente ideal en CLK. El skew está por debajo de 1 ps en este modelo y se conserva la precisión de cálculo en la tabla. Las fases internas se miden a 0.54 V. Las comparaciones de excitación usan los cruces monótonos observados durante conteo y su condición de captura. [Comparación temporal](20261126T212356Z_principal/comparacion_temporal.csv) · Márgenes RC (referencia histórica) · Rutas RC (referencia histórica) · Realimentación RC (referencia histórica) · [Fases](20261126T212356Z_principal/fases_pre_post.svg)

### Periodo y anchos de pulso

Se eligió 26 ns, con HIGH/LOW de 13/13 ns y margen de asentamiento de 3.061 ns frente al presupuesto de 10 ns del banco. El diseño considera la realimentación Q→T→J/K→D_JK, el tiempo para resolver el maestro durante LOW, el avance del esclavo durante HIGH y la distribución de CLK. La malla caracteriza el contador integrado a TT, 1.8 V, 27 °C y 10 fF. Los puntos válidos califican únicamente las combinaciones ensayadas de carga, proceso, tensión, temperatura y ciclo de trabajo. [Barrido pre](20261126T212356Z_principal/pre/barrido_pulsos.csv) · [Barrido RC](20261126T212356Z_principal/post/barrido_pulsos.csv)

| HIGH / LOW | Periodo | Pre-layout | Post-layout RC |
|---:|---:|---:|---:|
| 7 / 7 ns | 14 ns | 18/18 | 18/18 |
| 5 / 8 ns | 13 ns | 18/18 | 18/18 |
| 4.5 / 4.5 ns | 9 ns | 18/18 | 17/18 |
| 3 / 13 ns | 16 ns | 18/18 | 1/18 |
| 13 / 3 ns | 16 ns | 18/18 | 18/18 |
| 1 / 13 ns | 14 ns | 18/18 | 1/18 |
| 13 / 1 ns | 14 ns | 18/18 | 2/18 |

El menor periodo que pasó en esta malla RC fue 13 ns, con HIGH de 5 ns y LOW de 8 ns. El periodo nominal de 26 ns se usó para las dos vueltas, los reinicios y las pausas largas.

A 4.5/4.5 ns, el primer problema RC ocurrió en el acarreo `0111 → 1000`. Q3 cruzó tres veces a partir de 4.317 ns y el código asentado fue correcto. A 3/13 ns, el primer incremento produjo `0000` en lugar de `0001`. A 13/1 ns, la segunda captura de conteo retuvo `0001` cuando correspondía `0010`. Estos resultados separan un cruce espurio individual de una captura equivocada y muestran la influencia de ambas fases. Cruces a 9 ns (referencia histórica) · Capturas con HIGH corto (referencia histórica) · Capturas con LOW corto (referencia histórica)

Para medir la apertura efectiva de RST, se aplicó un cambio a −5, −3, −1.5, 0 y +1.5 ns respecto de la subida de CLK, tanto al asertar desde `0001` como al liberar desde `0000`. En pre-layout, el valor nuevo se capturó hasta −1.5 ns y el valor anterior a partir de 0 ns. En RC, el valor nuevo se capturó hasta −3 ns y el valor anterior a partir de −1.5 ns. En la malla RC, 3 ns de anticipación pasaron para ambas polaridades y −1.5 ns fue el primer desplazamiento probado que conservó la captura anterior. Las capturas siguientes comprobaron la aplicación del cambio. [Apertura pre](20261126T212356Z_principal/pre/barrido_reset.csv) · [Apertura RC](20261126T212356Z_principal/post/barrido_reset.csv) · Retardos de RESET (referencia histórica)

## Layout y verificación física

El top `CONTADOR4` mide 242.990 × 228.925 µm. Las cuatro filas de JK conservan sus geometrías y sus ramales de reloj tienen la misma longitud nominal. El troncal CLK M3 se alimenta desde su punto medio. La excitación y la alimentación salen por M4 a los rieles M5 de distribución. Q0, Q1, Q2 y T2 comparten rieles de realimentación entre los bits que los consumen. Los taps y cuerpos de los 197 NMOS y 197 PMOS se verificaron hasta GND y VDD respectivamente. Las capacitancias incidentes extraídas en CLK y Q0–Q3 fueron 161.79 fF y 97.99/80.88/81.09/54.50 fF respectivamente, incluidos acoplamientos, antes de agregar carga externa. [DRC de las nueve celdas](20261126T212356Z_principal/fisico/drc.log) · [Conectividad RC](20261126T212356Z_principal/fisico/conectividad_rc.json)

La extracción para LVS es jerárquica y preserva interfaces. Para simulación, Magic aplanó la jerarquía y habilitó capacitancia, acoplamiento y resistencia distribuida con umbrales de salida R y C de cero. Resultaron 3,100 resistencias y 2,336 capacitancias. Colapsar las resistencias recuperó las 201 redes DC y la identidad de terminales, propiedades y conexiones de los 394 MOS de la extracción jerárquica. El LVS contrastó esa extracción con Xschem usando el setup del PDK. Netgen expandió INV e inver para resolver la diferencia de nombres y obtuvo coincidencia única del top y equivalencia de sus ocho puertos. [Netlist LVS](20261126T212356Z_principal/fisico/CONTADOR4_lvs.spice) · [Netlist RC](20261126T212356Z_principal/fisico/CONTADOR4_RC.spice) · [Informe Netgen](20261126T212356Z_principal/CONTADOR4_lvs.out)

KLayout 0.30.12 abrió el GDSII con capas SKY130A. Confirmó un único top, ocho puertos asociados a sus formas, 394 canales, 104 taps de sustrato y 104 taps de pozo. El cotejo por capa y por transformación de instancia confirmó la geometría de JK_FF y sus siete celdas dependientes. El SHA-256 del GDSII principal es `3c3c4069da1940b29ecf0746eafcce804ddfb7da217cd3d5615dd90780ab04d5`. [Inventario KLayout](20261126T212356Z_principal/fisico/CONTADOR4_klayout.json) · [Captura](20261126T212356Z_principal/fisico/CONTADOR4_klayout.png) · Manifiesto GDSII (referencia histórica)

## Reproducción y recursos

Se regeneraron el netlist desde Xschem, el layout, DRC, ambas extracciones, LVS y GDSII en una corrida separada. Se repitió una vuelta equivalente de 18 capturas verificadas por modelo y el arranque con alimentación fija. Los códigos, cruces y criterios coincidieron. La mayor diferencia temporal fue 0.1645 ps post-layout, y la mayor diferencia en las capacitancias incidentes fue 0.00001 fF. Ambas inspecciones KLayout coincidieron. Los GDSII tienen el mismo hash tras normalizar las fechas de biblioteca y celda. [Cotejo independiente](cotejo_reproduccion.json) · Corrida independiente (referencia histórica) · [Guion de reproducción](scripts/reproduce.sh)

Se utilizó KLU para la red dispersa con 394 MOS y 3,100 resistencias. Un banco RC equivalente con SPARSE y TT completo comprobó los mismos estados, complementos y cruces desde el segundo RESET hasta el acarreo `0011 → 0100`. La desviación máxima de retardo de los siete cruces comparados fue 0.453 ps frente a un límite de cotejo de 30 ps. Se usó la biblioteca TT completa en todos los ensayos. La corrida nominal RC empleó 2 min 14 s, aproximadamente 396 MiB de RSS y cero swaps de proceso. Se limitaron a dos los procesos Ngspice simultáneos, con un hilo por proceso. Cotejo SPARSE/KLU (referencia histórica) · Log nominal RC (referencia histórica) · Herramientas y PDK (referencia histórica)

[Incidencias](INCIDENCIAS.md) · [Manifiesto de entradas](SHA256_ENTRADAS.txt) · [Manifiesto de entrega](SHA256SUMS.txt) · Validación de cierre (referencia histórica) · Integración del visor (referencia histórica)
