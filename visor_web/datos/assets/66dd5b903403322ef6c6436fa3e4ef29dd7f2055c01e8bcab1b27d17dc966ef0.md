# Actividad 1 · INV

**COMPLETO**

Fuente oficial: página 1 de @DOCUMENTACION_HISTORICA@/requisitos/Actividades_diseno_electronico.pdf.
Dos MOS complementarios, W/L = 0.42/0.15 µm. VTC en VTC.svg. VM es el cruce Vin = Vout. VIL y VIH son los cruces de pendiente −1 estimados por diferencias centrales e interpolación. VOH/VOL sin sufijo son valores de riel. Los márgenes conservadores usan VOH al VIL y VOL al VIH.

## Condiciones y resultados

SKY130A TT, Ngspice 47, 1.8 V, 27 °C, carga de 10 fF a tierra. DC de
0 a 1.8 V en pasos de 1 mV. Transitorio PWL con rampas de
100 ps, intervalos de 20 ns y paso solicitado de 10 ps. Muestreo en el centro
de cada intervalo. Criterios de la auditoría: LOW ≤ 0.54 V, HIGH ≥ 1.26 V.
Para detectar discrepancias adicionales se admitieron como límites exteriores
−18 mV y 1.818 V. AC no aplica a la comprobación lógica solicitada.

| Parámetro | Esquemático [V] | Extraído [V] |
|---|---:|---:|
| VOH_V | 1.799999987 | 1.799999987 |
| VOL_V | 3.056085457e-08 | 3.053832568e-08 |
| VM_V | 0.8317295005 | 0.8317277779 |
| VIL_V | 0.7120575869 | 0.7120576466 |
| VIH_V | 0.9163222237 | 0.9163199475 |
| VOH_limite_V | 1.750919133 | 1.75092065 |
| VOL_limite_V | 0.05579633897 | 0.0557922586 |
| NML_V | 0.656261248 | 0.656265388 |
| NMH_V | 0.8345969096 | 0.8346007023 |

Medidas individuales en medidas_dc.csv y medidas_transitorio.csv.
Los bancos incluyen un mapeo de puertos por nombre basado en el orden de cada
subcircuito. Para reproducir, desde una copia nueva de la corrida ejecute
`/usr/local/bin/ngspice -n -b pre.spice` y `/usr/local/bin/ngspice -n -b post.spice`.

## Matriz del PDF

| Requisito | Evidencia | Estado |
|---|---|---|
| 1. Xschem y puertos | inver.sch y referencia.spice de la revisión histórica coincidente por SHA-256. | Cumplido |
| 2. Ngspice y requisito particular | DC y transitorio nuevos en pre.log, medidas y gráficas. VTC, niveles y márgenes medidos. | Cumplido |
| 3. Layout en Magic | INV.mag idéntico al layout histórico conciliado. | Cumplido |
| 4. DRC | DRC completo histórico con cero errores en historico_work/magic.log, vinculado a la misma copia del layout por SHA-256. | Cumplido |
| 5. Extracción | extraido_lvs.spice y parasitos.spice nuevos, con configuración en extraccion.tcl. La extracción post-layout incluye capacitancias explícitas, sin red distribuida de resistencias. | Cumplido |
| 6. Simulación post-layout | DC y transitorio con parásitos, post.log, post_*.tsv, medidas y transitorio.svg. | Cumplido |
| 7. LVS | Coincidencia histórica sin error de propiedades en historico_work/lvs.out. La nueva extracción para LVS coincide con la histórica tras ignorar comentarios, blancos y mayúsculas. | Cumplido |
| 8. GDSII y KLayout | INV.gds exportado desde la copia exacta del layout. klayout.log comprueba hash, celda superior, capas, envolvente y todos los puertos mediante KLayout de Windows. | Cumplido |

Respaldo verificado: @RESPALDO_HISTORICO@/etapa2_20261123T222746Z/MANIFIESTO_SHA256.json. Trazabilidad en trazabilidad.json.
Las verificaciones DRC y LVS se conservaron sin repetirlas.
Los originales mantienen sus hashes; las salidas se generaron en esta carpeta.
