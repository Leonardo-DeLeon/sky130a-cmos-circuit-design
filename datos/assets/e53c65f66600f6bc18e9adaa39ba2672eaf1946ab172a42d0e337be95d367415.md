# Actividad 3 · NOR2

Estado de esta revisión: **COMPLETO**.

Fuente oficial: @DOCUMENTACION_HISTORICA@/requisitos/Actividades_diseno_electronico.pdf (página 1). CMOS complementario: dos PMOS en serie y dos NMOS en paralelo (W/L 0.42/0.15 µm). Tabla NOR: 1000.
Criterio de la corrida nominal: LOW ≤ 0.54 V, HIGH ≥ 1.26 V en los cuatro estados de entrada, con límites externos de −18 mV y 1.818 V. Son criterios de auditoría, no límites explícitos del PDF. Barrido de ambas entradas entre 0 y 1.8 V en pasos de 10 mV, con la otra a cada nivel de riel. TT, 27 °C, 1.8 V, carga 10 fF. En DC la carga capacitiva no determina el nivel estacionario. AC no aplica a la tabla lógica solicitada.

| Paso del PDF | Evidencia y resultado |
|---|---|
| 1. Xschem y puertos | NOR2_COMPACT.sch y NOR2_REFERENCE.spice de la revisión conciliada. El netlist histórico se conserva con su hash. El banco adapta el orden de puertos por nombre, de forma separada para pre y post. |
| 2. Ngspice | Nuevo DC: 8/8 barridos, 16/16 extremos; tabla_dc.csv, dc.svg y logs. Transitorio histórico en historico_work. |
| 3. Magic | NOR2_COMPACT.mag vinculado por SHA-256 o igualdad salvo fecha. |
| 4. DRC | Histórico DRC 0 en magic.log. |
| 5. Extracción | NOR2_COMPACT.spice y NOR2_POST.spice, extracción capacitiva histórica. |
| 6. Post-layout | Bancos, logs y resultados transitorios históricos en historico_work; DC extraído nuevo. |
| 7. LVS | NOR2_lvs.out, coincidencia histórica sin marcador de error de propiedades. |
| 8. KLayout | klayout_actual.json y NOR2_COMPACT.gds. Inspección histórica de Work vinculada al GDSII por SHA-256. |

Trazabilidad completa en trazabilidad.json. El modelo y demás entradas locales se respaldaron en @RESPALDO_HISTORICO@/etapa1_20261123T221824Z. Para repetir un barrido desde esta carpeta, ejecute `/usr/local/bin/ngspice -n -b NOMBRE.spice` usando un directorio nuevo con los mismos archivos. No se regeneraron las evidencias físicas históricas.

Fallos: ninguno.

## Requisitos particulares de la página 1

| Requisito | Evidencia | Estado |
|---|---|---|
| Estructura CMOS complementaria | Dos PMOS serie y dos NMOS paralelo, según NOR2_REFERENCE.spice. | Cumplido |
| Simulación y tabla de verdad | DC nuevo 1000 y transitorio histórico validado por Work. | Cumplido |
| Layout | NOR2_COMPACT.mag; coincidencia geométrica con la copia inspeccionada. | Cumplido |

| AB | Salida esperada | Vsal pre (V) | Vsal post (V) |
|---|---:|---:|---:|
| 00 | 1 | 1.799999945 | 1.799999945 |
| 01 | 0 | 3.056077749e-08 | 3.053824871e-08 |
| 10 | 0 | 2.813080144e-08 | 2.810899316e-08 |
| 11 | 0 | 4.540658329e-09 | 4.536915256e-09 |

Dependencias transitivas de los modelos TT y sumas verificadas: @RESPALDO_HISTORICO@/etapa1_20261123T221824Z/MODELOS_TT_SHA256.json.
Los barridos nuevos finalizaron con retorno 0 y 181 puntos finitos por banco.
