# Centralización de SKY130A

**Resultado COMPLETA · 26 de noviembre de 2026.** La raíz del proyecto es @PERFIL_HISTORICO@/Proyectos/SKY130A. El corte de seguimiento conserva 20 actividades completas, dos parciales y cinco pendientes. La última actividad de diseño cerrada es la 19, Flip-Flop JK. La actividad 20 sigue pendiente y su procedimiento para la Etapa 17 está en el directorio de trabajo.

## Organización y procedencia

- Se revisaron las ubicaciones .xschem, magic_practicas, documentacion_sky130, respaldos_cmos, .local/bin, .local/share, projects, proyectos y el volumen Windows. Los proyectos complementarios y el PDK conservan sus rutas. La raíz anterior estaba distribuida entre áreas de trabajo, entregas y documentación.
- Las 27 fichas siguen las cuatro categorías del PDF. Cada ficha identifica la unidad, la revisión y el directorio de resultados. Las vistas de simulaciones, verificaciones e informes apuntan a la misma unidad. Los datos, esquemáticos, layouts y GDSII permanecen en las rutas originales. La tabla de requisitos por página registra el criterio oficial y el corte de estado. [Inventario](INVENTARIO.md) · [Requisitos](REQUISITOS_PDF.md) · [Faltantes](FALTANTES.md)
- Se reutilizó la auditoría de 2026-11-24, que comprobó 1,277 rutas, 5,128 entradas de 20 manifiestos digitales, menús y aperturas. Se conservaron catálogo, inventario, scripts y registros de prueba en un respaldo permanente. El visor emplea su propia copia mantenible del catálogo y las fichas leen los estados de la matriz canónica. Se agregaron 12 netlists distintos de dispositivos cotejados contra los manifiestos de las revisiones, con 13 referencias de catálogo porque PREDEC_AB también figura dentro de DEC38. Auditoría (referencia histórica) · Respaldo (referencia histórica)
- Las rutas revisadas incluyen los scripts de reproducción anclados en su etapa, los modelos y archivos rc de /usr/local/share/pdk/sky130A, el rc de Magic del árbol open_pdks que requiere el lanzador histórico y el espejo NMOS de Windows. Los bancos de las variantes analógicas se consultan con su configuración y los artefactos guardados. El catálogo, sus auxiliares y la evidencia permanente se resuelven fuera de /tmp.
- El nuevo `circuitos` vive en 06_Visor_Circuitos y el enlace se instaló en @PERFIL_HISTORICO@/.local/bin/circuitos. El acceso histórico `compuertas` quedó restaurado desde el respaldo de 2026-11-24 a las 19:53 UTC. El original, el manifiesto con su ruta absoluta, la validación histórica y el archivo instalado coinciden en `0b0e56942148b252b3dca0e55f63e39fca03e067c6a0cc116692214b389f7962`. Prueba de restauración (referencia histórica)

## Comprobaciones actuales

| Comprobación | Resultado y evidencia |
|---|---|
| Preservación | 1,296 archivos coinciden con la línea base y 12 netlists adicionales con sus huellas propias. El cambio autorizado en esa línea base es la restauración de `compuertas`. Se cotejaron 30 copias de respaldo. Integridad (referencia histórica) |
| Rutas y fichas | 27 actividades, 1,289 rutas de archivo y 61 enlaces de la raíz resueltos. Se inspeccionaron las referencias de los índices. Comprobación (referencia histórica) · Inventario en terminal (referencia histórica) |
| Apertura EDA y documentos | Ventanas confirmadas para el banco JK en Xschem, layout JK en Magic, GDSII NOR2 en KLayout Windows con `-ne -nc`, SVG, PNG y PDF oficial. Los tres últimos se abrieron con Edge InPrivate. Magic avisó del timestamp cero preexistente de la subcelda OR2. Las aperturas validan consultas de la revisión. Aperturas (referencia histórica) |
| Resultados guardados | Ngspice cargó el RAW de CS_AMP con 25,008 muestras de `v(vout)`. Se consultaron un TSV de INV, una tabla CSV y el informe de JK. Se generó y analizó un SVG auxiliar a partir del TSV. Resultados guardados (referencia histórica) |
| Lanzadores | Ambos menús se ejecutaron desde la raíz y /tmp en shells nuevos de inicio que cargaron el PATH. `compuertas --comprobar` reportó cero problemas. El visor enumeró sus 27 actividades, consultó evidencia y canceló una reproducción sin la palabra de confirmación. Terminales (referencia histórica) · Menú de circuitos (referencia histórica) · Menú histórico (referencia histórica) |
| Contexto Codex | El CLI 0.172.0 cargó el AGENTS.md específico, el directorio de trabajo y las cuatro Skills desde el contexto del proyecto. La prueba ejecutada fuera del aislamiento de la sesión resolvió el acceso al estado de ejecución de Codex. Contexto (referencia histórica) |

El manifiesto activo de la actividad 30 coincide en 120 de 136 entradas. El cotejo actual identificó exactamente las 16 diferencias de la auditoría anterior, en doce logs y cuatro SVG. El historial de Xschem ya difería de su respaldo de noviembre 24 al inicio. Su huella actual, la de Ngspice y las configuraciones incluidas en la línea base permanecieron iguales después de las pruebas.

El informe reutiliza el cierre técnico previo de cada actividad. Durante esta reorganización se comprobaron aperturas y datos guardados. La prueba de reproducción verificó la cancelación. Para trabajos futuros, el procedimiento de la Etapa 17 y las reglas de incorporación al catálogo quedan disponibles en el directorio de trabajo (referencia histórica).

Árbol real (referencia histórica) · SHA-256 de archivos nuevos (referencia histórica) · Huella de destinos de enlaces (referencia histórica) · Versiones comprobadas (referencia histórica)
