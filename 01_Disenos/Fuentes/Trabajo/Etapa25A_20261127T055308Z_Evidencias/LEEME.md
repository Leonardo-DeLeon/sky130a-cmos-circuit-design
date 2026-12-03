# SKY130A · evidencias de la Etapa 25A

Empiece por el [resumen ejecutivo](RESUMEN_EJECUTIVO_ETAPA25A.md), el [registro de hallazgos](CIERRE_HALLAZGOS.csv) y el [índice de evidencias](INDICE_EVIDENCIAS.md). Extraiga el ZIP completo para seguir los enlaces relativos de los informes.

## Integridad y revisión externa

1. Verifique la huella externa mediante `sha256sum -c ETAPA_25A_CORRECCIONES_SKY130A.zip.sha256` junto al ZIP.
2. Desde la raíz extraída, verifique las copias con `sha256sum -c SHA256SUMS_ETAPA25A.txt`. Cada archivo del ZIP salvo el propio listado tiene una entrada.
3. En `Espejo` use `sha256sum -c SHA256SUMS_REVISION_CANONICA.txt` para acreditar los 136 archivos del espejo y su manifiesto histórico. El ZIP histórico exacto y las versiones activas diferenciadas están en la misma zona.
4. En `NOR2/historico` y `AND2/historico` puede comprobar las copias originales con `sha256sum -c SHA256SUMS.txt`. El material histórico de RING5 se incluye por selección. Sus manifiestos originales conservan el inventario de la fuente completa.
5. En RING5, use el mapa para restar los pares de columnas del CSV de terminales. Los extremos, las duraciones y las tablas comparativas están en el [informe](INFORME_TENSIONES_RING5.md). Los RAW locales instrumentados se representan mediante cuatro CSV de ondas a trap 0.5 ps y tablas para las 20 corridas, con las huellas de todos los RAW.

Los bancos nuevos utilizan el PDK SKY130A instalado. Para reproducir una corrida, conserve la estructura de rutas relativas, use un destino independiente y establezca `PDK_ROOT=/usr/local/share/pdk` y `PDK=sky130A`. Ejecute desde la carpeta del banco con el comando guardado. La biblioteca de modelos y sus dependencias están identificadas por SHA-256 en [el registro TT](Registros/MODELOS_TT_SHA256.csv). Los scripts, bancos y rutas originales recuperados del espejo se incluyen como evidencia de la entrega histórica. El flujo de esa revisión ya está verificado en la [matriz formal](MATRIZ_ESPEJO_CORRIENTE.md).
