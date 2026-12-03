# Guía de uso de circuitos SKY130A

## Abrir Ubuntu y localizar el proyecto

1. Inicia **Ubuntu** desde Inicio en Windows. También puedes abrir PowerShell y ejecutar `wsl -d Ubuntu`. Si hay varias distribuciones, `wsl -l -v` muestra el nombre y la versión. Este proyecto usa Ubuntu con WSL2 y WSLg.
2. Ejecuta `cd @PERFIL_HISTORICO@/Proyectos/SKY130A`.
3. Ejecuta `circuitos`. El acceso en `~/.local/bin` también funciona desde otros directorios. Si ese directorio queda fuera del PATH de una sesión, ejecuta `@PROYECTO_HISTORICO@/06_Visor_Circuitos/circuitos`.
4. Elige la categoría y el número oficial. Las categorías son 1 compuertas, 2 combinacionales, 3 secuenciales y 4 analógicos. La entrega aparece primero con revisión, carpeta, condiciones y alcance. La opción 20 de la actividad, cuando aparece, conserva otras variantes y subceldas. Los accesos históricos generales están en `6 → 7` del menú principal.

`compuertas` conserva el lanzador histórico y su propio menú. Para presentar las 27 actividades con el estado canónico y las revisiones verificadas usa `circuitos`.

## Opciones en cada actividad

| Opción | Consulta |
|---:|---|
| 1 | Esquemático en Xschem. Abre una copia temporal de consulta. |
| 2 | Testbench Xschem de la revisión. En 3, 4, 5, 7, 8, 9, 10 y 11 abre el banco de 25B. |
| 3 / 4 | Resultados pre-layout / post-layout. Dentro de cada fase se ofrecen OP/DC, AC, transitorio, tablas, medidas temporales y PVT según evidencia. |
| 5 | Comparativas pre/post, mediciones y caracterizaciones complementarias. Aquí se muestran curvas que superponen las dos fases. |
| 6 / 7 | Layout en Magic mediante copia temporal, o GDSII original en KLayout Windows en modo visor (`-ne -nc`). |
| 8 / 9 | DRC y LVS guardados. Busca el conteo de violaciones y el resultado de coincidencia de la celda superior. |
| 10 | Extracción. C es capacitiva, RC es resistiva y capacitiva distribuida. Los dispositivos para LVS y los registros de configuración se ofrecen por separado. |
| 11 / 12 | Informe, limitaciones, incidencias, procedencia y manifiestos en 11. Matriz de la actividad en 12. |
| 13 | Evidencias por los ocho pasos del PDF. |
| 14 | Carpeta de resultados de la revisión. |
| 15 | Reproducción explícita cuando hay un flujo preparado. |
| 16 | Inventario por rubro, rutas, procedencia y faltantes del visor. |
| 17 | Testbench histórico relacionado, cuando está registrado. |
| 18 | Símbolo, bancos SPICE pre/post y dependencias. Los archivos SPICE se leen en terminal. |
| 19 / 20 | Capturas físicas e inspección KLayout, o selección de otras variantes. |

Al elegir una sola evidencia, el visor la abre directamente. Con varias pide elegir archivo. Las opciones disponibles dependen de los archivos registrados. Desde el menú principal, `6 → 9` reúne la matriz de 243 criterios, los hallazgos y los documentos de 25A–25C. La [guía de demostración](GUIA_DEMOSTRACION_27_ACTIVIDADES.md) indica qué evidencias elegir.

### Formas de onda y tablas guardadas

Un RAW abre Ngspice con los datos archivados. Escribe `display` para identificar los vectores. Usa `plot v(señal)` con WSLg o `asciiplot v(señal)` en terminal. `quit` regresa al menú. Para CSV, TSV y otros datos tabulares puedes leer la tabla o elegir columnas X e Y en la opción de graficar de su fase. La vista SVG temporal se genera a partir de esas columnas. Para pulsos estrechos y tiempos documentados usa las mediciones archivadas. El trazado auxiliar puede muestrear filas en tablas largas. Para Markdown y CSV paginados, `q` cierra el paginador.

### Reproducción y regreso

Para una prueba autorizada, elige 15, selecciona la receta, lee su área de trabajo y confirma con `REPRODUCIR` exactamente en mayúsculas. El ejecutor crea una corrida nueva y fechada. Para cancelar usa Intro o escribe `CANCELAR`. La cancelación vuelve a la actividad sin iniciar el flujo. La consulta de una actividad, Xschem, Magic, KLayout, RAW o tablas utiliza los archivos existentes.

Cierra la ventana EDA para recuperar el menú del terminal. Escribe `0` para volver un nivel. Repite `0` hasta **Circuitos SKY130A**. En ese menú `0` sale.

## Ejemplos para presentar

- **Compuerta NOR2.** `1 → 3 → 2` abre TB_NOR2_COMPACT de 25B. Consulta pre en 3 y post en 4. En 10 elige C y después compara con los dispositivos para LVS. En 5 puedes contrastar la curva nominal.
- **Combinacional RCA4.** `2 → 14 → 5` muestra la comparación del caso 64. Contrasta la suma asentada 17→16 con el pulso en Cout. Usa 11 para abrir las limitaciones digitales.
- **Secuencial contador.** `3 → 20 → 2` abre el banco. En 4 abre la secuencia post y señala RESET síncrono, dos vueltas, pausa y desbordamiento. En 5 consulta los retardos.
- **Analógico operacional.** `4 → 32` abre primero la entrega de dos etapas. En 5 consulta los Bode y el CSV de carga. En 19 consulta la evidencia física y en 20 accede al antecedente de una etapa.
