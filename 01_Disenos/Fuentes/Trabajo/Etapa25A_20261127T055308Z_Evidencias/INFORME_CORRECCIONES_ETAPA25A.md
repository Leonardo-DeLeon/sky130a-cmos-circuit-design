# Informe de correcciones · SKY130A Etapa 25A

La base es la auditoría de la Etapa 24, con 243 criterios y 18 hallazgos. La Etapa 25A atendió H-01, H-02, H-03, H-09 y H-15. El PDF oficial tiene dos páginas y SHA-256 `bbdde7a0815a6c6e3df0b8aeac725788554c836102cd0115417d5423d5420fa7`. [Alcance del PDF docente](<../../../../04_Documentacion/REQUISITOS_PDF.md>) · [Texto oficial extraído en Etapa 24](Fuentes/ETAPA24_PDF_TEXTO.txt)

## Seguimiento del PDF

| Actividad | Cambios de evidencia o estado |
|---:|---|
| 3 y 4 | Los pasos 2 y 6 de la página 1 quedan cumplidos. Se incorporan el transitorio esquemático y su comparación con el post histórico. El contraste analítico previo de AND2 queda acreditado como comparación de implementaciones. |
| 30 | Los nueve criterios referencian ahora la recuperación canónica. Los pasos 2 y 6 y el objetivo de polarización pasan a CUMPLE. El paso 5 conserva la observación de alcance capacitivo. |
| 33 | Los pasos 2 y 6 quedan CUMPLE CON OBSERVACIONES por el alcance de la prueba y las excursiones medidas. El objetivo de oscilación y retardos conserva su acreditación. |

La matriz de 243 filas conserva las referencias históricas y agrega campos de evidencia y clasificación en las 15 filas afectadas. Los informes originales de la Etapa 24 siguen validados con su manifiesto de 116 entradas. Quedan 13 hallazgos de la Etapa 24 fuera del alcance autorizado y un hallazgo nuevo abierto. [Seguimiento](MATRIZ_CUMPLIMIENTO_ACTUALIZADA.csv) · [Cierre](CIERRE_HALLAZGOS.csv)

## Preservación e integración

El respaldo está en `@RESPALDO_HISTORICO@/Etapa25A_20261127T055308Z_verificado`. Se cotejaron 156 entradas, entre ellas 142 archivos de la copia activa del espejo, el estado canónico, el catálogo y los índices afectados. Los manifiestos de las revisiones iniciales se verificaron con 85/85 (NOR2), 94/94 (AND2) y 401/401 (RING5). El manifiesto de la unidad histórica RING5 conserva 1,580/1,580 entradas válidas. Las copias del espejo y las versiones originales de cada log y gráfico conservan sus huellas. [Manifiesto del respaldo](Registros/RESPALDO_SHA256.csv) · [Comprobación técnica](Registros/validacion_tecnica.log)

La integración enlaza los complementos eléctricos de 3, 4 y 33 y la revisión canónica y matriz de 30. El 1:1 histórico en Windows sigue disponible para el lanzador `compuertas`. El inventario y los índices se regeneran desde el catálogo. `compuertas` conserva SHA-256 `0b0e56942148b252b3dca0e55f63e39fca03e067c6a0cc116692214b389f7962`. [Archivos y enlaces actualizados](Registros/INTEGRACION.csv) · [Comprobación del visor](Registros/circuitos_comprobar.log)

## Incidencias

**H-25A-01 queda abierto.** A 1.8 V RING5 presenta VGS y VDS de polaridad inversa en pre y post-layout RC con respecto a los intervalos publicados. El caso de estrés pre añade excesos del extremo de 1.95 V, y el ensayo RC a 1.85 V conserva la observación de polaridad. La medición distingue ambos extremos del rango. Se conserva la revisión definitiva con su tensión nominal y la Etapa 25B queda pendiente de aprobación. [Expediente eléctrico de RING5](INFORME_TENSIONES_RING5.md)

El visor reportó que la pantalla WSLg era inaccesible en la sesión. Se verificaron los archivos y ejecutables en su comprobación de inventario. La inspección del GDSII del espejo se realizó con la API de KLayout y se cotejó con el informe gráfico histórico. [Inspección actual](Espejo/KLAYOUT_GDS_VERIFICACION.json)
