# Actividad 4 · AND2

Estado de esta revisión: **COMPLETO**.

Fuente oficial: @DOCUMENTACION_HISTORICA@/requisitos/Actividades_diseno_electronico.pdf (página 1). NAND más inversor: 6 MOS y dos etapas. Alternativa por De Morgan: dos inversores de entrada más NOR, 8 MOS y dos etapas por camino. La comparación de esa alternativa es analítica. Tabla AND: 0001.
Criterio de la corrida nominal: LOW ≤ 0.54 V, HIGH ≥ 1.26 V en los cuatro estados de entrada, con límites externos de −18 mV y 1.818 V. Son criterios de auditoría, no límites explícitos del PDF. Barrido de ambas entradas entre 0 y 1.8 V en pasos de 10 mV, con la otra a cada nivel de riel. TT, 27 °C, 1.8 V, carga 10 fF. En DC la carga capacitiva no determina el nivel estacionario. AC no aplica a la tabla lógica solicitada.

| Paso del PDF | Evidencia y resultado |
|---|---|
| 1. Xschem y puertos | AND2_COMPACT.sch y AND2_REFERENCE.spice de la revisión conciliada. El netlist histórico se conserva con su hash. El banco adapta el orden de puertos por nombre, de forma separada para pre y post. |
| 2. Ngspice | Nuevo DC: 8/8 barridos, 16/16 extremos; tabla_dc.csv, dc.svg y logs. Transitorio histórico en historico_work. |
| 3. Magic | AND2_COMPACT.mag vinculado por SHA-256 o igualdad salvo fecha. |
| 4. DRC | Histórico DRC 0 en magic.log. |
| 5. Extracción | AND2_COMPACT.spice y AND2_POST.spice, extracción capacitiva histórica. |
| 6. Post-layout | Bancos, logs y resultados transitorios históricos en historico_work; DC extraído nuevo. |
| 7. LVS | AND2_lvs.out, coincidencia histórica sin marcador de error de propiedades. |
| 8. KLayout | klayout_actual.json y AND2_COMPACT.gds. Inspección histórica de Work vinculada al GDSII por SHA-256. |

Trazabilidad completa en trazabilidad.json. El modelo y demás entradas locales se respaldaron en @RESPALDO_HISTORICO@/etapa1_20261123T221824Z. Para repetir un barrido desde esta carpeta, ejecute `/usr/local/bin/ngspice -n -b NOMBRE.spice` usando un directorio nuevo con los mismos archivos. No se regeneraron las evidencias físicas históricas.

Fallos: ninguno.

## Requisitos particulares de la página 1

| Requisito | Evidencia | Estado |
|---|---|---|
| NAND más inversor | AND2_REFERENCE.spice; seis MOS, dos etapas. | Cumplido |
| Comparación de implementaciones | LEEME.md e INFORME.md. Comparación analítica frente a De Morgan con ocho MOS y dos etapas por camino, sin medidas atribuidas a la alternativa. | Cumplido |

| AB | Salida esperada | Vsal pre (V) | Vsal post (V) |
|---|---:|---:|---:|
| 00 | 0 | 3.056085868e-08 | 3.053857983e-08 |
| 01 | 0 | 3.05607197e-08 | 3.053858398e-08 |
| 10 | 0 | 3.056087521e-08 | 3.05385964e-08 |
| 11 | 1 | 1.799999986 | 1.799999986 |

Dependencias transitivas de los modelos TT y sumas verificadas: @RESPALDO_HISTORICO@/etapa1_20261123T221824Z/MODELOS_TT_SHA256.json.
Los barridos nuevos finalizaron con retorno 0 y 181 puntos finitos por banco.
