# Actividad 6 · comparación XOR2

Estado: **COMPLETO**.

Las variantes tienen la misma función XOR y criterios de prueba. La tabla
comparacion_xor2.csv contiene los niveles DC pre y post bajo condiciones
idénticas. Consulte INFORME.md de CMOS y @MAGIC_HISTORICO@/XOR_SKY130/etapa1_20261123T221824Z_XOR2_NAND/INFORME.md para las curvas,
los bancos, los criterios y la evidencia de los ocho pasos.

| Topología | MOS | Área envolvente GDSII (µm²) | tPLH/tPHL máx. pre (ps) | tPLH/tPHL máx. post (ps) |
|---|---:|---:|---:|---:|
| CMOS | 12 | 1509.21875 | 269.533 / 226.959 | 521.283 / 417.380 |
| Red de NAND | 16 | 2060.4375 | 501.288 / 368.804 | 877.745 / 622.408 |

Valores históricos de Work, conservados en historico_work/klayout_actual.json
y historico_work/xor_recalculado.json. Retardos al cruce de 0.9 V, flancos de
100 ps, carga 10 fF, TT, 1.8 V y 27 °C. Corresponden a estas dos geometrías
y bancos. Las simulaciones nuevas son DC.
