# Incidencias · Etapa 18

| Etapa | Registro y corrección | Resultado |
|---|---|---|
| Lectura del PDF | `pdftotext` falta en WSL. Se decodificaron las dos páginas con sus mapas ToUnicode y se cotejó el hash con la ficha de requisitos. | [Texto y fuente](referencias/PROCEDENCIA.md). |
| Diagnóstico eléctrico | La primera prueba del analizador exigía que 1 MHz quedara por debajo de un vigésimo del corte para todas las cargas, incluidos 50 y 100 fF. Esas dos cargas se usan solo en AC. Se aplicó el criterio a la carga de 10 fF del transitorio. | Fallo inicial (referencia histórica) y respuesta nominal (referencia histórica). |
| Postprocesado principal | El script de comparación todavía se estaba preparando al terminar las simulaciones. El paso inicial terminó con código 2. Se ejecutó el comparador al terminar su preparación y se cotejó el resultado con la repetición integral. | Comandos y códigos (referencia histórica) y [cotejo](cotejo_reproduccion.json). |
| KLayout | WSL aislado rechazó la conexión Vsock. Se repitió con interoperabilidad autorizada para inspeccionar el GDSII original y salvar la captura dentro de la corrida. | Error inicial (referencia histórica) y [resultado principal](20261126T221216Z_principal/fisico/klayout.log). |
| Vistas Xschem | La exportación directa sin pantalla generó SVG vacíos y la ejecución gráfica de exportación alcanzó el tiempo límite. Se regeneraron las dos vistas en modo texto con `xschem zoom_full` y `xschem print svg`. | Intento inicial (referencia histórica), [esquemático](20261126T221216Z_principal/vistas_xschem/inver.svg) y [banco](20261126T221216Z_principal/vistas_xschem/TB_INV_AMP.svg). |
