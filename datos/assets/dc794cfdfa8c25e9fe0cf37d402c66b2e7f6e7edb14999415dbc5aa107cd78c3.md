# Actividad 6 · XOR2_NAND

Estado de esta revisión: **DC APROBADO; ver informe conjunto**.

Fuente oficial: @DOCUMENTACION_HISTORICA@/requisitos/Actividades_diseno_electronico.pdf (página 1). Diseño CMOS a nivel transistor. Tabla XOR: 0110. Comparación física y temporal en el informe conjunto.
Criterio de la corrida nominal: LOW ≤ 0.54 V, HIGH ≥ 1.26 V en los cuatro estados de entrada, con límites externos de −18 mV y 1.818 V. Son criterios de auditoría, no límites explícitos del PDF. Barrido de ambas entradas entre 0 y 1.8 V en pasos de 10 mV, con la otra a cada nivel de riel. TT, 27 °C, 1.8 V, carga 10 fF. En DC la carga capacitiva no determina el nivel estacionario. AC no aplica a la tabla lógica solicitada.

| Paso del PDF | Evidencia y resultado |
|---|---|
| 1. Xschem y puertos | XOR2_NAND.sch y XOR2_NAND_REFERENCE.spice de la revisión conciliada. El netlist histórico se conserva con su hash. El banco adapta el orden de puertos por nombre, de forma separada para pre y post. |
| 2. Ngspice | Nuevo DC: 8/8 barridos, 16/16 extremos; tabla_dc.csv, dc.svg y logs. Transitorio histórico en historico_work. |
| 3. Magic | XOR2_NAND.mag vinculado por SHA-256 o igualdad salvo fecha. |
| 4. DRC | Histórico DRC 0 en XOR2_NAND_magic.log. |
| 5. Extracción | XOR2_NAND.spice y XOR2_NAND_POST.spice, extracción capacitiva histórica. |
| 6. Post-layout | Bancos, logs y resultados transitorios históricos en historico_work; DC extraído nuevo. |
| 7. LVS | XOR2_NAND_lvs.out, coincidencia histórica sin marcador de error de propiedades. |
| 8. KLayout | klayout_actual.json y XOR2_NAND.gds. Inspección histórica de Work vinculada al GDSII por SHA-256. |

Trazabilidad completa en trazabilidad.json. El modelo y demás entradas locales se respaldaron en @RESPALDO_HISTORICO@/etapa1_20261123T221824Z. Para repetir un barrido desde esta carpeta, ejecute `/usr/local/bin/ngspice -n -b NOMBRE.spice` usando un directorio nuevo con los mismos archivos. No se regeneraron las evidencias físicas históricas.

Fallos: ninguno.

## Requisitos particulares de la página 1

| Requisito | Evidencia | Estado |
|---|---|---|
| CMOS a nivel transistor | XOR2_NAND_REFERENCE.spice y subcircuito NAND con cuatro MOS. | Cumplido |
| Comparación de topologías, área y retardo | Informe conjunto de la actividad 6, junto a la corrida CMOS. | Cumplido |

| AB | Salida esperada | Vsal pre (V) | Vsal post (V) |
|---|---:|---:|---:|
| 00 | 0 | 2.908933545e-09 | 2.908837876e-09 |
| 01 | 1 | 1.799999986 | 1.799999986 |
| 10 | 1 | 1.799999994 | 1.799999994 |
| 11 | 0 | 2.908933557e-09 | 2.908837888e-09 |

Dependencias transitivas de los modelos TT y sumas verificadas: @RESPALDO_HISTORICO@/etapa1_20261123T221824Z/MODELOS_TT_SHA256.json.
Los barridos nuevos finalizaron con retorno 0 y 181 puntos finitos por banco.
