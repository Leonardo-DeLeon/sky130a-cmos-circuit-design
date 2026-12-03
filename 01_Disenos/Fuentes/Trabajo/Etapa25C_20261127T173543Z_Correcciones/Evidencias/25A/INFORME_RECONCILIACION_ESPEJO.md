# Reconciliación del espejo de corriente NMOS

**H-03 cerrado.** La revisión canónica 1:1 se recuperó en `Espejo/Espejo_Corriente_NMOS_1a1_historico` desde el miembro exacto de la entrega de Work. La copia activa Windows conserva su ubicación y contenido. Se respaldó todo su inventario de archivos y se verificaron las copias antes de publicar la revisión. [Manifiesto del respaldo](<../../../Etapa25A_20261127T055308Z_Evidencias/Registros/RESPALDO_SHA256.csv>)

| Comprobación | Resultado |
|---|---|
| ZIP histórico interno, CRC y huellas | 137 miembros únicos, incluidos 136 archivos inventariados y el manifiesto original. SHA-256 `ec764aa75cb2e37949aae43bd6505a399b3a8eaf3b987aee9c4f3ecfe1852db9`. ZIP original (referencia histórica) |
| Identidad del manifiesto | Bytes históricos iguales a la copia activa. SHA-256 `948b6956e42cc5bdcf328d2260776cbf7b512bfb87d36b7c9b63635652becc99`. Manifiesto original (referencia histórica) |
| Recuperación histórica | 136/136 huellas coinciden después de escribir las copias. El manifiesto adicional contempla 137 huellas y usa rutas relativas desde `Espejo`. [Manifiesto adicional](<../../../Etapa25A_20261127T055308Z_Evidencias/Espejo/SHA256SUMS_REVISION_CANONICA.txt>) |
| Copia activa vs. histórica | 120/136 iguales. Los 16 derivados activos también coinciden con sus miembros en la carpeta homónima del ZIP exterior de Work. Cada versión derivada se guardó en `Espejo/Derivados_activos` con su nombre relativo y su SHA-256. [Cotejo de archivos](<../../../Etapa25A_20261127T055308Z_Evidencias/Espejo/COTEJO_RECUPERACION.csv>) |
| GDSII | Identidad exacta en el histórico, el activo y la revisión recuperada. SHA-256 `4095dcf4a08fa651b7f363f95b814c202b9b4bb83615bf34ef2e48727c191721`. GDSII canónico (referencia histórica) · [Lectura KLayout actual](<../../../Etapa25A_20261127T055308Z_Evidencias/Espejo/KLAYOUT_GDS_VERIFICACION.json>) |

## Procedencia y alcance

Las diferencias son 12 logs con un cambio en la línea de progreso de Ngspice y cuatro SVG reexportados. Los datos numéricos, esquemático, layout, GDSII y resultados físicos del 1:1 conservan sus huellas. El cotejo por miembro incluye la descripción original de cada diferencia. La Etapa 25A acredita las simulaciones del espejo con sus bancos, logs y resultados recuperados. [Procedencia de ambas copias](<../../../Etapa25A_20261127T055308Z_Evidencias/Espejo/procedencia.json>) · [Detalle Etapa 24](<../../../Etapa25A_20261127T055308Z_Evidencias/Fuentes/ETAPA24_COTEJO_ESPEJO_136.csv>)

El histórico de Magic produjo dos netlists, uno de dispositivos para LVS y otro con C concentrada. La extracción para simulación contiene dos capacitores de interconexión y su alcance queda limitado a capacitancias. RING5 conserva su extracción RC distribuida por separado.

**H-15 cerrado.** La matriz formal reúne nueve criterios del mismo espejo 1:1 y referencia los archivos exactos recuperados. Las dos variantes didácticas 1:2 conservan sus propios esquemas, bancos y resultados. [Matriz formal](MATRIZ_ESPEJO_CORRIENTE.md)
