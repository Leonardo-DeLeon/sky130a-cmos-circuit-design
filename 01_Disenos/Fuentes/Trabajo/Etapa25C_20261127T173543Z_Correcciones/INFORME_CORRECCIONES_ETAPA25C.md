# Informe de correcciones · Etapa 25C

El flujo de la página 1 §1 y la numeración 1–20 y 27–33 se cotejaron contra las dos páginas del PDF oficial. SHA-256 `bbdde7a0815a6c6e3df0b8aeac725788554c836102cd0115417d5423d5420fa7`. Se recuperaron las evidencias de la auditoría 24, la reconciliación y caracterización 25A, y los bancos y evaluación 25B. La etapa usa sus datos guardados y consultas de interfaz. [Alcance del PDF docente](<../../../../04_Documentacion/REQUISITOS_PDF.md>) · [Requisitos](Evidencias/PDF/REQUISITOS_PDF.md) · [Índice](INDICE_EVIDENCIAS.md)

| Hallazgo | Actuación de 25C | Evidencia |
|---|---|---|
| H-06 | Se documentaron fallos transitorios de Cout, LT/GT, XNOR2 y DEC38, con extremos asentados, umbrales, tiempos y condiciones. | [Digital](INFORME_LIMITACIONES_DIGITALES.md) |
| H-07 | Se documentaron secuencias de arranque, RESET, retención y temporización nominal y se enlazaron bancos probados en las entregas. | [Digital](INFORME_LIMITACIONES_DIGITALES.md) |
| H-08 | Se corrigió la celda de magnitud Vth BSIM4 mediante una fe de erratas con la tabla completa. El OP arroja 1.0451807280128607 V pre y 1.0453327482747989 V post. | [Fe de erratas](CORRECCION_DOCUMENTAL_ACT31.md) |
| H-10 | Se documentaron frecuencia, periodo, arranque y limitación de carga de RING5. La cobertura de polaridad y magnitud se conserva como H-25A-01 abierto, B. | [Analógico](INFORME_LIMITACIONES_ANALOGICAS.md) |
| H-11 | Se cotejaron las medidas nominales, la ventana de seguidor, el margen a 1 pF, la referencia externa y la geometría ABBA. | [Analógico](INFORME_LIMITACIONES_ANALOGICAS.md) |
| H-14 | Se actualizó el visor y los índices, se incorporó el acceso general a matrices y se comprobaron consultas y aperturas. | [Visor](INFORME_MEJORAS_VISOR.md) · [Pruebas](REGISTRO_PRUEBAS.md) |
| H-18 | Se distinguieron identidad binaria, geometría, red reducida y equivalencia acotada. Las fichas enlazan el cotejo que corresponda al alcance de extracción. | [Analógico](INFORME_LIMITACIONES_ANALOGICAS.md) · [Cotejo](Registros/COTEJO_EXTRACCIONES.csv) |

Se creó una unidad fechada y se verificaron las 44 copias del respaldo previo antes de editar. Las escrituras en el proyecto se limitan a la unidad nueva, la integración del visor, los índices administrados, el README y el corte canónico. La fe de erratas y los complementos se guardaron en la nueva unidad. El cotejo posterior de la línea base de 3,921 archivos verificó la preservación de los originales, incluidos los manifiestos de origen. [Respaldo](Registros/RESPALDO.json) · [Preservación](Registros/PRESERVACION_DESPUES.sha256) · [Cambios](Registros/CAMBIOS_SHA256.csv)

La matriz incorporó columnas de 25C y conserva las 243 filas con sus 209 CUMPLE y 34 CUMPLE CON OBSERVACIONES. Se añadieron referencias y notas sin recalificar resultados históricos. La comparación de 31 señala la errata como corregida y documenta la polarización externa. La comparación de RING5 distingue el alcance del RAW de Etapa 23 de la posterior adquisición de los terminales RC en 25A. [Matriz](MATRIZ_CUMPLIMIENTO_ACTUALIZADA.csv)

La etapa se cierra con H-25A-01 abierto B. Los cuatro hallazgos de 25D se mantienen abiertos y su ejecución queda sujeta a aprobación. [Seguimiento](CIERRE_HALLAZGOS.csv) · [Propuesta](PROPUESTA_ETAPA25D.md)
