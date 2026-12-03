# Limitaciones digitales · H-06 y H-07

El PDF, página 1 §1 pasos 2 y 6, pide verificar el comportamiento pre y post-layout. §2 II y III establecen las funciones. Una muestra asentada verifica el valor después del margen de estabilización. Para evaluar hazards se sigue toda la transición y se cuentan cruces e intervalos. Un pulso puede cambiar la lectura de una etapa receptora, disparar lógica sensible a flancos o interrumpir una habilitación aunque ambos extremos cumplan su tabla. Las conclusiones aplican a los vectores, cargas y condiciones ensayados. Las rutas originales y SHA-256 de cada copia están en [ORIGEN_EVIDENCIAS.csv](Registros/ORIGEN_EVIDENCIAS.csv). [Alcance del PDF docente](<../../../../04_Documentacion/REQUISITOS_PDF.md>)

## H-06 · Combinacionales

Los casos usan SKY130A TT, 1.8 V, 27 °C, estímulos PWL de 0 a 1.8 V y 10 fF por salida externa. FA, RCA, CMP2 y CMP4 usan flancos de 100 ps y el mismo umbral interpolado de 0.9 V para los anchos pre y post RC. Las redes entre bloques conservan su carga interna. El ancho mide el intervalo entre los cruces pertinentes.

| Circuito y revisión | Transición | Salida y extremos lógicos | Ancho pre → post RC | Consecuencia y evidencia |
|---|---|---|---|---|
| Full Adder · `20261124T043549Z_r01` | Caso 54, ABCin 111 → 101, cae B | Cout, 1 → 1 | 0.322 → 2.090 ns | C1 cae a 305.35 ps y C2 sube a 2389.05 ps post. Cout cae hasta −8.66 mV durante el intercambio de ramas de acarreo. [Pre](Evidencias/13/pre_glitches.csv) · [Post](Evidencias/13/post_glitches.csv) · [Onda](Evidencias/13/peor_glitch_cout.svg) |
| Full Adder · misma revisión | Caso 53, 111 → 100, B y Cin alineadas | S, 1 → 1 | 0.386 → 2.563 ns | Pulso bajo hasta −18.15 mV post. El caso 87 ensaya el mismo vector con desfase, 0.124 → 2.448 ns. [Pre](Evidencias/13/pre_glitches.csv) · [Post](Evidencias/13/post_glitches.csv) |
| RCA4 · `20261124T054525Z_r03` | Caso 64, A=1011, B=0101 → 0100, Cin=1 | Cout, 1 → 1. S3:S0, 0001 → 0000 | Cout 0.518 → 4.490 ns | El pulso bajo de FA0 se ensancha en C1/C2/C3 a 2.636/3.447/4.294 ns post. S1–S3 (0 → 0) tienen pulsos altos post de 1.910/2.763/3.616 ns. S0 realiza su flanco. La suma asentada cambia de 17 a 16. [Estímulos](Evidencias/14/estimulos_RCA4_02.csv) · [Pulsos](Evidencias/14/RCA4_comparacion_pulsos.csv) · [Onda](Evidencias/14/RCA4_hazard_FA0.svg) |
| CMP2 · `20261124T061021Z_r02` | Caso 15, A=00 → 10, B=11 | LT, 1 → 1. EQ y GT, 0 → 0 | 0.388 → 2.907 ns | LT cae a 1.890 mV post mientras GT y EQ permanecen por debajo de 0.9 V. La relación A<B queda temporalmente sin salida activa. [Pulsos](Evidencias/15/CMP2_comparacion_pulsos.csv) · [One-hot](Evidencias/15/comparacion_onehot.csv) · [Onda](Evidencias/15/CMP2_glitch.svg) |

El CMP4 `20261124T062634Z_r02` recibió el hazard del CMP2 a través de sus bloques alto y bajo. La salida esperada de cada fila es 1 en ambos extremos y las otras dos son 0. En los casos sin enmascaramiento el pulso bajo deja las tres salidas por debajo de 0.9 V durante el intervalo indicado. En los casos 5 y 6 el bloque alto tiene prioridad y el nivel activo post se mantuvo por encima de 1.794 V. [Transferencia por caso](Evidencias/16/hazards_transferencia.csv) · [Detalle de señales](Evidencias/16/hazards_senales.csv) · [Onda del bloque alto](Evidencias/16/CMP4_hazard_H.svg) · [Onda del bloque bajo](Evidencias/16/CMP4_hazard_L.svg) · [Enmascaramiento](Evidencias/16/CMP4_hazard_enmascarado.svg)

| Caso | A inicial → final | B inicial → final | Señal interna · ancho pre → post RC (ns) | Salida activa · ancho pre → post RC (ns) |
|---:|---|---|---|---|
| 0 | 0000 → 1000 | 1100 → 1100 | LT_H · 0.344 → 3.242 | LT · 0.340 → 3.147 |
| 1 | 0000 → 1000 | 1111 → 1111 | LT_H · 0.342 → 3.235 | LT · 0.339 → 3.141 |
| 2 | 0011 → 1011 | 1100 → 1100 | LT_H · 0.342 → 3.235 | LT · 0.339 → 3.140 |
| 3 | 0100 → 0110 | 0111 → 0111 | LT_L · 0.342 → 3.015 | LT · 0.350 → 3.141 |
| 4 | 1000 → 1010 | 1011 → 1011 | LT_L · 0.342 → 3.015 | LT · 0.350 → 3.141 |
| 5 | 1000 → 1010 | 0111 → 0111 | LT_L · 0.342 → 3.009 | GT · sin cruce espurio a 0.9 V |
| 6 | 0100 → 0110 | 1011 → 1011 | LT_L · 0.342 → 3.009 | LT · sin cruce espurio a 0.9 V |
| 7 | 1100 → 1100 | 0000 → 1000 | GT_H · 0.321 → 3.264 | GT · 0.319 → 3.189 |

### Observaciones cotejadas en 25B

| Circuito y revisión | Secuencia y estados | Fenómeno medido y comparación | Evidencia |
|---|---|---|---|
| XNOR2 · `etapa4B_XNOR2_20261124T015229Z` | Caso 13, AB 00 → 11 con flancos de 100 ps. Y 1 → 1. | Pulso bajo de **270.322 ps** pre-layout 25B a 0.9 V. Las corridas de la Etapa 4B para el mismo vector y carga registran **407.715 ps pre y 677.884 ps post C a 1.44 V**. El contraste histórico usa un umbral común. Con 25B cambia la definición de ancho. | [Cruces 25B](Evidencias/07/25B/transiciones.csv) · [Onda 25B](Evidencias/07/25B/ondas.svg) · [Mediciones históricas](Evidencias/07/glitches.csv) |
| DEC38 · `20261124T035624Z_r03` | Caso 77, ABC 101 → 010. Y5=1 inicialmente y Y2=1 al final, las demás=0 en cada extremo. Flancos de 150 ps con 100 ps entre inicios sucesivos. | **286.786 ps pre** con todas las Y por debajo de 0.9 V en la ventana de destino. El histórico del mismo caso y umbral da 286.786 ps pre y 850.474 ps post RC. El receptor puede perder temporalmente la selección. | [Cruces 25B](Evidencias/11/25B/transiciones.csv) · [Ventanas pre](Evidencias/11/pre_ventanas_onehot.csv) · [Ventanas post](Evidencias/11/post_ventanas_onehot.csv) |
| DEC38 · misma revisión | Caso histórico 2, ABC 000 → 011. Y0 → Y3 son las selecciones válidas, Y1 se espera 0 → 0. B y C alineadas, flancos de 150 ps. | **55.380 ps** sobre 0.9 V en Y1 post RC, con pico de 0.915445 V. En el pre la tabla de pulsos ajenos a extremos está vacía. La activación transitoria no alcanza el HIGH asentado de 1.44 V. | [Pulsos pre](Evidencias/11/pre_glitches.csv) · [Pulsos post](Evidencias/11/post_glitches.csv) · [Onda histórica](Evidencias/11/glitch_mas_ancho.svg) |

## H-07 · Secuenciales

En las cuatro revisiones se usó TT, 1.8 V, 27 °C y 10 fF en cada salida externa. Los cruces se miden a 0.90 V, las bandas de retención son ≤0.54 V y ≥1.26 V, y los bancos nominales aplican flancos PWL de 100 ps. En los circuitos maestro-esclavo el maestro abre en LOW y el esclavo en HIGH. Con DLY6 (réplica de seis inversores), `EN_M = NOR(CLK,DLY6)` y `EN_S = CLK AND DLY6` separan el cierre de la apertura. El setup mide desde el cruce de la entrada hasta CLK↑, y el hold desde CLK↑ hasta el cruce de la entrada siguiente. Un hold medido negativo indica que la captura se conserva para ese desplazamiento externo en el banco. Las mallas de setup, hold y anchos acotan los casos probados en TT. La evidencia carece de garantía temporal para todo PVT, flancos y cargas.

### 17 · Latch SR · 20261124T065918Z_principal

NOR cruzadas, S y R activos en alto. SR=10 fija Q/Qbar=10, SR=01 fija 01, SR=00 retiene tras inicialización. SR=11 es la condición prohibida y fuerza 00. La liberación simultánea deja indeterminado el estado que resuelve. En t=0 con SR=00 ambas salidas parten cerca de 0.815 V y resuelven 01 pre y 10 RC antes del primer RESET. El mando dirigido recupera un estado válido. HOLD verificado durante 998.8 ns por estado en ambos modelos. SET→Q↑ da 425.835–425.839 ps pre y 532.126–532.188 ps RC. RESET→Q↓ da 87.121–87.160 ps pre y 102.818 ps RC. Es asíncrono. [Informe](Evidencias/17/INFORME.md) · [Retardos](Evidencias/17/comparacion_retardos.csv) · [Arranque](Evidencias/17/arranque.svg) · [Liberación](Evidencias/17/liberacion.svg)

**Demostración.** En `3 → 17 → 2` abre TB_LATCH_SR. Consulta la secuencia en 5 y los bancos SPICE en 18. Marca RESET 10 ns, su liberación a 20 ns, SET 1020 ns y su liberación a 1030 ns. Muestra HOLD, SR=11 y la recuperación con SET/RESET. [Secuencia](Evidencias/17/transitorio.svg) · [Ventanas post](Evidencias/17/post/ventanas.csv)

### 18 · Flip-Flop D maestro-esclavo · 20261124T164654Z_principal

Con CLK=D=0 y sin estado impuesto, Q/Qbar empieza 01 pre y 10 RC. El primer ascenso captura 0 en ambos modelos. Con periodo 20 ns, captura en CLK↑, retiene en CLK↓ y verifica nueve flancos. A 0.90 V, CLK↑→Q↑ mide 0.7544 → 3.5276 ns y CLK↑→Q↓ 0.4153 → 1.9941 ns. Separación de las dos fases en subida/bajada a 0.54 V de 0.193/0.149 ns pre y 1.139/1.201 ns RC. En los mandos S/R del maestro hubo solape de hasta 74.7 ps post a 0.54 V. Q/Qbar conservaron sus cruces esperados y S/R no coincidieron por encima de 0.90 V en la secuencia definitiva. En la malla RC los primeros setup válidos fueron 0.400 ns para 0 y 0.500 ns para 1. Los primeros hold válidos fueron −0.400 y −0.300 ns, y HIGH/LOW pasaron por primera vez a 2.50 ns para ambos bits. [Barridos](Evidencias/18/comparacion_barridos.csv) · [Fases](Evidencias/18/fases_en_latches.csv) · [Retardos](Evidencias/18/comparacion_temporal.csv)

**Demostración.** En `3 → 18 → 2` abre TB_DFF_MS. En 5 compara CLK, D, QM y Q/Qbar, incluyendo un cambio de D después de CLK↓. En 18 consulta los SPICE funcionales y en 3/4 las capturas guardadas. [Secuencia](Evidencias/18/transitorio_pre_post.svg) · [Fases](Evidencias/18/fases_pre_post.svg) · [Captura post](Evidencias/18/post/captura.csv)

### 19 · Flip-Flop JK · 20261124T184815Z_principal

El DFF captura `D_JK = J·Qbar + (NOT K)·Q`. Se prepara RESET con J=0/K=1 o SET con J=1/K=0 antes de pedir HOLD o toggle. El reloj nominal de 26 ns tiene fases de 13 ns. Pasaron 17 capturas y seis toggles consecutivos sin cruces extra de Q/Qbar. Los ensayos de HIGH de 65 ns conservaron un toggle por flanco. Dos casos exploratorios con SPARSE partieron cerca de 0.815 V, con recuperación demostrada por mandos dirigidos y barrido KLU inicializado. La separación pre/post de los mandos de ambos latches fue positiva a 0.54 V. En SET se observó un pulso interno bajo de D_JK de 0.350 → 2.022 ns a 0.90 V después del cierre del maestro. CLK↑→Q↑ fue 0.786–0.787 → 3.979–3.982 ns, CLK↑→Q↓ 0.420 → 2.054–2.055 ns. El primer setup válido RC más exigente fue K para 1 a 1.50 ns. Los primeros hold RC válidos de J (0/1) fueron −1.00/−0.75 ns y los de K −1.25/−0.75 ns. Los primeros HIGH y LOW válidos en RC fueron de 2.50 ns. [Capturas](Evidencias/19/post/captura.csv) · [Cruces internos](Evidencias/19/post/pulsos_internos.csv) · [Malla](Evidencias/19/comparacion_barridos.csv) · [Cotejo de solver](Evidencias/19/cotejo_sparse_klu.csv)

**Demostración.** En `3 → 19 → 2` abre TB_JK_FF. En 5 muestra RESET, SET, HOLD y los ciclos 7–12 con J=K=1. Sigue un flanco y verifica que los cambios de J/K en HIGH no causen otra captura. [Secuencia](Evidencias/19/secuencia_pre_post.svg) · [Toggle](Evidencias/19/toggle_pre_post.svg) · [Retardos](Evidencias/19/comparacion_flancos.csv)

### 20 · Contador síncrono de cuatro bits · 20261126T212356Z_principal

Cuatro JK comparten CLK y el RESET síncrono activo en alto. Q/Qbar puede comenzar cerca de 0.815 V. El banco afirma RST antes del primer ascenso, comprueba 0000 y reserva dos ascensos de RESET antes de liberarlo en LOW. Con periodo 26 ns y HIGH/LOW de 13/13 ns las 46 capturas incluyen dos vueltas y pausas. Los códigos retienen durante HIGH, LOW y las bajadas fuera de las transiciones de captura. En RC la separación mínima EN_M/EN_S fue 1.143/1.203 ns. Los márgenes internos J/K mínimos antes/después de CLK fueron 7.878/0.540 ns pre y 6.924/2.725 ns RC. En el barrido RC, RST cambió el valor capturado a −3 ns y el punto −1.5 ns conservó el anterior. Los máximos CLK→Q fueron 0.788 ns pre y 5.522 ns RC, ambos en la subida de Q0. [Secuencia comparada](Evidencias/20/secuencia_comparada.csv) · [Retardos](Evidencias/20/comparacion_temporal.csv) · [RST](Evidencias/20/post/barrido_reset.csv)

En la malla reducida RC, 7/7 ns y 5/8 ns (HIGH/LOW) verificaron 18/18, igual que 13/3 ns. El periodo mínimo ensayado con 18/18 fue 13 ns con reparto 5/8 ns. A 9 ns, con 4.5/4.5 ns, Q3 cruza tres veces en 0111→1000 aun con código final correcto. A 3/13 ns se pierde el primer incremento y a 13/1 ns la segunda captura. El pulso 1/13 ns también falla la malla RC. [Malla pre](Evidencias/20/pre/barrido_pulsos.csv) · [Malla post](Evidencias/20/post/barrido_pulsos.csv) · [Cruces a 9 ns](Evidencias/20/post/pulso_4.5_4.5/codigos_transitorios.csv)

**Demostración.** En `3 → 20 → 2` abre TB_CONTADOR4. Muestra RST durante los dos primeros flancos, 1111→0000 y la pausa con CLK sostenido. Compara el ensayo nominal con el CSV de 9 ns. [Onda post](Evidencias/20/post/secuencia_post.svg)
