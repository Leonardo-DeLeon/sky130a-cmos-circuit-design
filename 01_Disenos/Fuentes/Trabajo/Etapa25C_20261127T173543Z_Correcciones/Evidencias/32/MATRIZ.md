# Matriz de cumplimiento · actividad 32

**Revisión `20261127T032118198076986Z_principal` · OPAMP_2STAGE.** Criterios de ingeniería nominales TT, 1.8 V, 27 °C y 100 fF. Criterios y tolerancias (referencia histórica) · [Informe técnico](INFORME.md)

| Origen | Requisito | Estado | Evidencia de la revisión |
|---|---|---|---|
| PDF p. 2, IV, 32 | Operacional CMOS de dos etapas | Cumplido | Par diferencial NMOS con espejo PMOS, etapa PMOS de fuente común con carga activa y MIM integrado. Esquema (referencia histórica) |
| PDF p. 1, paso 1 | Esquemático Xschem y definición de puertos | Cumplido | Seis puertos. Vista de la primera etapa, símbolo y cinco bancos ejecutables. Vista adaptada (referencia histórica) · Símbolo (referencia histórica) · [Netlist de referencia](<../../../Etapa22_20261127T030801Z_Act32_OPAMP_2STAGE/20261127T032118198076986Z_principal/OPAMP_2STAGE.spice>) |
| PDF p. 1, paso 2 | Ngspice DC, AC y transitorio | Cumplido | 79.959 dB, PM 70.936°, seguidor estable. DC, cargas, Cc, rechazo y transitorios documentados. Pre (referencia histórica) · Bancos directos (referencia histórica) |
| PDF p. 1, paso 3 | Layout Magic SKY130A | Cumplido | 12 MOS, 12 taps, MIM de 22 × 22 µm. ABBA para diferencial y espejo. Layout (referencia histórica) |
| PDF p. 1, paso 4 | DRC completo | Cumplido | `drc(full)`, cero violaciones. Magic (referencia histórica) |
| PDF p. 1, paso 5 | Extraer dispositivos y parásitos | Cumplido | 1 072 R, 429 C, 12 MOS y un MIM identificados. Dispositivos (referencia histórica) · RC original (referencia histórica) · Cotejo (referencia histórica) |
| PDF p. 1, paso 6 | Simulación post-layout | Cumplido | Ganancia 79.879 dB, PM 69.092°, GM 12.44 dB, UGB de lazo 10.964 MHz. Polarización, rechazo, slew, THD y excursión cotejados. Métricas (referencia histórica) |
| PDF p. 1, paso 7 | LVS Netgen | Cumplido | Coincidencia única con el setup del PDK. Seis puertos equivalentes, MOS y MIM incluidos. Informe LVS (referencia histórica) |
| PDF p. 1, paso 8 | Inspección KLayout y GDSII | Cumplido | Top, jerarquía, puertos, canales, MIM y capas inspeccionados con KLayout nativo y Windows. Informe nativo (referencia histórica) · Windows (referencia histórica) · SHA-256 (referencia histórica) |
| Etapa 22 | Reimportación aislada | Cumplido | DRC cero y LVS único obtenidos de la lectura del GDSII. DRC (referencia histórica) · [LVS](<../../../Etapa22_20261127T030801Z_Act32_OPAMP_2STAGE/20261127T032118198076986Z_principal/fisico/reimportado/OPAMP_2STAGE_gds_lvs.out>) |
| Etapa 22 | Estabilidad nominal y robustez exploratoria | Cumplido | Ganancia ≥40 dB, PM ≥60°, GM ≥6 dB, margen BSIM4 >0, potencia ≤150 µW, asentamiento ≤1 µs y sobreimpulso ≤25 % en nominal pre y post. A 1 pF se midió PM 58.04°. [Criterios evaluados](<../../../Etapa22_20261127T030801Z_Act32_OPAMP_2STAGE/20261127T032118198076986Z_principal/validacion_electrica.json>) · PVT y cargas (referencia histórica) |
| Etapa 22 | Resistencia de anulación | No aplicable | Se evaluó 3 kΩ en compensación de 500 fF. La revisión usa el MIM de 982.5 fF y cumple las metas nominales con un solo pasivo. [Compensación](<../../../Etapa22_20261127T030801Z_Act32_OPAMP_2STAGE/20261127T032118198076986Z_principal/pre/compensacion.csv>) |
| Etapa 22 | Reproducción independiente y manifiestos | Cumplido | Comparación reproducida con tolerancias fijadas, conectividad RC verificada en ambas corridas, DRC y LVS originales y reimportados. [Cotejo](<../../../Etapa22_20261127T030801Z_Act32_OPAMP_2STAGE/COTEJO_REPRODUCCION.csv>) · Entradas (referencia histórica) · Manifiesto principal (referencia histórica) |
| Etapa 22 | Integración en circuitos y preservación | Cumplido | Estado 26 completas, 0 parciales y 1 pendiente. Ficha 32 con antecedente histórico y revisión definitiva. Índices y visor verificados. Integración (referencia histórica) · Comprobación (referencia histórica) |
