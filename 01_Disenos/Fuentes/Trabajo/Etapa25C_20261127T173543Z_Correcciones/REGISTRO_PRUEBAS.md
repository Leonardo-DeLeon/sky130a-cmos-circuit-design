# Pruebas de la Etapa 25C

Entorno del proyecto en Ubuntu WSL2. `PDK_ROOT=/usr/local/share/pdk` y `PDK=sky130A`. Las pruebas de consulta no ejecutaron bancos ni reproducciones. El directorio de partida de las pruebas de CLI fue `/tmp`. Las aperturas usaron WSLg e interoperabilidad con Windows.

| Prueba | Resultado | Registro |
|---|---|---|
| `python3 -B 06_Visor_Circuitos/vistas.py --comprobar` | 0, 27 fichas y 155 enlaces. | [Vistas](Registros/vistas_comprobar.log) |
| `circuitos --comprobar` | 0, 27 actividades, 2,075 rutas y 155 enlaces. WSLg accesible y cero problemas de rutas o herramientas. | [Comprobación](Registros/circuitos_comprobar.log) |
| `circuitos --inventario` | 0, fichas de las 27 entregas con bancos y procedencias. | [Inventario](Registros/circuitos_inventario.log) |
| Navegación | 27/27 entregas, opción 13 con los ocho pasos. 54 consultas de fase sin archivos de la otra fase ni de comparativas. | [Registro por actividad](Registros/NAVEGACION_27.csv) · [Log](Registros/PRUEBAS_VISOR.log) |
| Banco de 25B | Xschem mostró el banco de NOR2. Se leyó su SPICE archivado desde la opción 18 y un RAW pre de 17,104 muestras desde la opción 3. | [Banco](Registros/banco_25b.log) · [RAW](Registros/pre_25b_raw.log) · Copia RAW (referencia histórica) |
| Fases separadas | NOR2 post mostró su propio archivo histórico. La comparación quedó en la opción 5. | [Post](Registros/post_guardado.log) |
| Extracción C y RC | Opción 10 abrió C de NOR2 y RC distribuida de CURRENT_SOURCE en rutas separadas. | [C](Registros/extraccion_capacitiva.log) · [RC](Registros/extraccion_rc.log) |
| Analógicos 30, 32 y 33 | Espejo 1:1 recuperado y matriz, operacional definitivo y su variante, informe de RING5 y clasificación B. | [Espejo](Registros/espejo_recuperado.log) · [Operacional](Registros/opamp_variantes.log) · [RING5](Registros/ring5_informe.log) |
| Informes y matrices | Lectura en terminal de Markdown y CSV, incluida la matriz general y el seguimiento. | [Matriz](Registros/matriz_proyecto.log) · [Hallazgos](Registros/hallazgos_proyecto.log) |
| CSV, SVG y PNG | Se leyó el CSV XNOR2 de 25B, se comprobó el SVG auxiliar por XML y se leyó el PNG físico de 2300 × 850 px. SVG y PNG archivados tuvieron ventana confirmada. | [SVG generado](Registros/grafica_csv.svg) · [Aperturas](Registros/APERTURAS_GUI.log) |
| Xschem, Magic y KLayout | Ventanas confirmadas para TB_NOR2_COMPACT, OPAMP_2STAGE, layout JK_FF y GDSII NOR2_COMPACT. Total gráfico 6/6 con SVG y PNG. | [Aperturas](Registros/APERTURAS_GUI.log) |
| Cancelación | RING5 pidió `REPRODUCIR`. Se escribió `CANCELAR`. Volvió al menú con cero subprocesos y cero corridas. | [Cancelación](Registros/reproduccion_cancelada.log) |
| Preservación | 3,921/3,921 huellas iguales antes y después. `compuertas` conserva la huella solicitada. | [Registro](Registros/PRESERVACION.log) · [Manifiesto previo](Registros/PRESERVACION_ANTES.sha256) · [Posterior](Registros/PRESERVACION_DESPUES.sha256) |

La sesión aislada devolvió un error de socket de WSL al intentar interoperar. Las aperturas se verificaron en la sesión con interoperabilidad autorizada. Edge mostró avisos del perfil temporal sobre la ruta UNC, con las ventanas SVG y PNG confirmadas. La primera prueba del archivo post de NOR2 detectó que su nombre `waveforms.txt` debía clasificarse como transitorio. Se corrigió esa clasificación y se repitió la navegación. [WSLg](Registros/WSLG.log) · [Windows](Registros/ESCRITORIO_WINDOWS.log)

Los datos de la Etapa 25B se consultaron mediante sus archivos archivados. El alcance probatorio de 25C es navegación, acceso a evidencias, documentación y preservación. Los resultados eléctricos, DRC, LVS y extracciones corresponden a sus corridas históricas identificadas.
