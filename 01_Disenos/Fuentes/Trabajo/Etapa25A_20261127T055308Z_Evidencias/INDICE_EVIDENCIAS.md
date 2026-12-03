# Índice de evidencias de la Etapa 25A

| Hallazgo | Lectura principal | Datos, bancos y evidencias reproducibles |
|---|---|---|
| H-01 NOR2 | [Informe](INFORME_NOR2_PRE_TRANSITORIO.md) | [Banco](NOR2/PRE_tt_27.spice) · [Log](NOR2/ngspice.log) · [Ondas pre](NOR2/NOR2_pre_waveforms.txt) · [Ondas post](NOR2/historico/historico_work/NOR2_waveforms.txt) · [Muestras](NOR2/estados_asentados.csv) · [Métricas comparadas](NOR2/comparacion_transiciones.csv) · [Gráfica](NOR2/formas_pre_post.svg) · [Acercamientos](NOR2/transiciones.svg) · [Evidencia física](NOR2/historico/historico_work/NOR2_COMPACT.gds) |
| H-02 AND2 | [Informe](INFORME_AND2_PRE_TRANSITORIO.md) | [Banco](AND2/PRE_tt_27.spice) · [Log](AND2/ngspice.log) · [Ondas pre](AND2/AND2_pre_waveforms.txt) · [Ondas post](AND2/historico/historico_work/AND2_waveforms.txt) · [Muestras](AND2/estados_asentados.csv) · [Métricas comparadas](AND2/comparacion_transiciones.csv) · [Gráfica](AND2/formas_pre_post.svg) · [Acercamientos](AND2/transiciones.svg) · [Comparación histórica de topologías](AND2/historico/INFORME.md) · [Evidencia física](AND2/historico/historico_work/AND2_COMPACT.gds) |
| H-03 espejo | [Reconciliación](INFORME_RECONCILIACION_ESPEJO.md) | ZIP histórico (referencia histórica) · [Cotejo y rutas de los 16 derivados](Espejo/COTEJO_RECUPERACION.csv) · [Manifiesto original](Espejo/Espejo_Corriente_NMOS_1a1_historico/MANIFIESTO_SHA256.json) · [Manifiesto de recuperación](Espejo/SHA256SUMS_REVISION_CANONICA.txt) · [GDSII](Espejo/Espejo_Corriente_NMOS_1a1_historico/espejo_corriente.gds) |
| H-15 espejo | [Matriz del 1:1](MATRIZ_ESPEJO_CORRIENTE.md) | Cada criterio enlaza los archivos de su revisión. Las dos filas didácticas enlazan sus evidencias 1:2. |
| H-09 y H-25A-01 RING5 | [Informe](INFORME_TENSIONES_RING5.md) | [Tensiones](RING5_TENSIONES_TERMINALES.csv) · [Mapa D/G/S/B](RING5/mapa_terminales.csv) · [Intervalos](RING5/intervalos_fuera_de_rango.csv) · [Frecuencia](RING5/frecuencia.csv) · [Convergencia](RING5/convergencia_terminales.csv) · [Huellas de RAW](RING5/SHA256_RAW.csv) · [Cotejo CSV/RAW](RING5/COTEJO_CSV_RAW.csv) · [Extracción RC](RING5/historico/fisico/RING5_RC.spice) · [DRC](RING5/historico/fisico/drc.log) · [LVS](RING5/historico/fisico/RING5_lvs.out) · [GDSII](RING5/historico/fisico/RING5.gds) |
| Seguimiento | [Matriz de 243 criterios](MATRIZ_CUMPLIMIENTO_ACTUALIZADA.csv) · [Cierre de hallazgos](CIERRE_HALLAZGOS.csv) | [Alcance del PDF docente](<../../../../04_Documentacion/REQUISITOS_PDF.md>) · [Pruebas](REGISTRO_PRUEBAS.md) · [Archivos preservados](Registros/ARCHIVOS_PRESERVADOS.csv) · [Cambios de integración](Registros/INTEGRACION.csv) |

## RING5 · ondas de terminales y bancos

Cada CSV de terminales contiene las 110,020 muestras de la corrida trap 0.5 ps y conserva la precisión binaria de los datos exportados. Los bancos, logs y comandos de los cinco ensayos de cada caso se conservan en el mismo árbol. Los cuatro RAW históricos del banco de referencia se incluyen para cotejar la frecuencia y los vectores comunes.

| Caso | Banco instrumentado de referencia | CSV de terminales completo | RAW histórico |
|---|---|---|---|
| A · pre 1.8 V | [Trap 2 ps](RING5/pre/C_pos/trap_2ps/banco.spice) | [Trap 0.5 ps](RING5/pre/C_pos/trap_0.5ps/nodos_terminales.csv) | Ondas (referencia histórica) |
| B · RC 1.8 V | [Trap 2 ps](RING5/post/C_pos/trap_2ps/banco.spice) | [Trap 0.5 ps](<RING5/pre/C_pos/trap_0.5ps/nodos_terminales.csv>) | Ondas (referencia histórica) |
| C · pre 1.85 V | [Trap 2 ps](RING5/pre/VDD_1p85/trap_2ps/banco.spice) | [Trap 0.5 ps](<RING5/pre/C_pos/trap_0.5ps/nodos_terminales.csv>) | Ondas (referencia histórica) |
| D · RC 1.85 V | [Trap 2 ps](RING5/post/VDD_1p85/trap_2ps/banco.spice) | [Trap 0.5 ps](<RING5/pre/C_pos/trap_0.5ps/nodos_terminales.csv>) | Ondas (referencia histórica) |

Los 20 RAW instrumentados se guardan en las carpetas de corrida de la unidad local y se identifican por ruta, SHA-256 y dimensiones. Los resúmenes del ZIP incluyen las 20 corridas, cuatro ventanas, 16 MOS y cinco diferencias terminales en cada corrida.
