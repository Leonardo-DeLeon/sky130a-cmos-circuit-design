# H-13 · AND2_COMPACT.ext del respaldo parcial de CMP2

**Cerrado por recuperación exacta y reconciliación documentada.** El archivo esperado se recuperó de `AND2_SKY130/AND2_COMPACT.ext` en el ZIP histórico `@DOCUMENTACION_HISTORICA@/auditorias_work/Auditoria_SKY130A_20261123.zip`. SHA-256 del ZIP `7a0b8cac44e1a55f0a7eee54791405a2abe0d7f64260dd822fc3936414f87ad7`. Se encontraron el mismo miembro y la misma huella en cuatro ZIP de respaldo. Se examinaron 28 archivos directos y 32 miembros de archivos. Se reutilizó el índice 25D para identificar la discrepancia y se buscaron únicamente miembros de AND2.

| Miembro conservado | SHA-256 |
|---|---|
| [Copia recuperada](Registros/Etapa26/AND2_COMPACT.ext.esperado) | `f7e3ef36035df140f327242ddbc49448a8f30baa3256a763a8c1eaf880dbdf3e` |
| [Copia del respaldo parcial](Registros/Etapa26/AND2_COMPACT.ext.discrepante) | `2d706ef016cd60f2b3cc361f4b68cb4ad868bfb2814a204006587434bf9c8e21` |

El manifiesto afectado sigue sellado en `@RESPALDO_HISTORICO@/etapa12_20261124T060503Z_CMP2/magic_practicas/AND2_COMPACT_2026-10-19/etapa1_20261123T221824Z/historico_work/SHA256.json`. Su huella es `417e2de8c62b8951025e1f2b33b62f545721e8350436c8644ce2c873931e15f7`. El cotejo directo de esa carpeta sigue dando una diferencia de bytes. Los 26 registros ajenos a capacitancias son iguales y están en el mismo orden. Los 14 registros de capacitancia coinciden al tratar cada par de nodos como no orientado y conservar el valor; el orden de las líneas y de algunos pares explica la diferencia textual. La auditoría histórica y los respaldos conservan sus copias.

La entrega oficial de AND2 sella su propio miembro con huella `2d706e…`. Pasaron su manifiesto de revisión, los bancos de transición pre y post y el cotejo de netlist con `AND2_REFERENCE.spice`. CMP2 r02 sella su extracción local de AND2 con `cffa07e…` y sus entradas oficiales son esquema, símbolo, layout y GDSII locales. Se verificaron sus entradas y su revisión definitiva, incluido el netlist RC, el LVS y el GDSII. Las dos acreditaciones usan sus respectivas revisiones.
El paquete de revisión conserva el inventario de búsqueda y el cotejo de ambas revisiones.
