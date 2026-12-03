# Mejoras del visor · H-14

Se conservaron las cuatro categorías y los números oficiales 1–20 y 27–33. El enlace en `~/.local/bin/circuitos` resuelve el lanzador desde cualquier directorio. `proyecto.py` une los nombres y estados del corte canónico con las revisiones en `catalogo.json`.

## Actividades y procedencia

El menú abre la entrega definitiva y muestra revisión, ubicaciones del esquema y layout, condiciones y límites. La opción 20 reúne otras variantes y subceldas donde existen. Se priorizó la variante CMOS de XOR2 y la de carga PMOS integrada de fuente común, según los objetivos del PDF. Se conservan XOR2 NAND y CS_AMP como comparaciones verificadas. OPAMP_1STAGE tiene acceso didáctico desde 32 y el espejo 1:1 recuperado ocupa la entrega de 30. Los accesos históricos generales se conservan en `6 → 7`. Las fichas generadas priorizan la misma entrega y conservan las numeraciones de enlaces existentes.

## Bancos y resultados

- La opción 2 abre bancos Xschem de la revisión. Las ocho rutas de 25B coinciden con su inventario verificado. La opción 17 muestra antecedentes Xschem registrados y la 18 separa símbolos, dependencias y bancos SPICE pre/post. Se indexaron decks nominales archivados de SR, DFF, JK y contador, y bancos conservados de CURRENT_SOURCE, OPAMP_2STAGE y RING5.
- El inventario contiene 31 variantes vinculadas a actividades y 245 bancos (Xschem, antecedentes y SPICE). Las 27 entregas tienen banco Xschem y SPICE en ambas fases. La inspección de dependencias directas encontró las referencias en sus ubicaciones de origen o bibliotecas configuradas. Los pasos de validación de cada entrega conservan la comprobación histórica. PREDEC_AB es subcelda con evidencia física y OPAMP_1STAGE es antecedente esquemático, con los faltantes propios de sus alcances reflejados en las fichas. [Inventario](Registros/INVENTARIO_BANCOS.csv) · [Referencias](Registros/REFERENCIAS_BANCOS.csv) · [Bancos 25B](Evidencias/25B/INVENTARIO_TESTBENCHES_XSCHEM.csv)
- Las opciones 3 y 4 muestran resultados de su propia fase. Hay grupos para OP/DC, AC, transitorios, tablas de verdad, mediciones temporales y PVT según los datos existentes. La opción 5 reúne comparativas, métricas y caracterizaciones complementarias. En 30, la gráfica archivada del transitorio exclusivamente post aparece en post. Se indica su origen recuperado.
- La gráfica auxiliar lee columnas de tablas guardadas y genera un SVG temporal. Los RAW se consultan con los vectores guardados. Xschem y Magic abren copias temporales. KLayout recibe el GDSII con `-ne -nc`.

## Físico y documentación

La opción 10 distingue extracción capacitiva C, RC distribuida, registros de extracción y dispositivos para LVS. Las opciones 6–9 abren Magic, GDSII, DRC y LVS, y la opción 19 aloja capturas físicas e inspección. La opción 11 enlaza informes, límites, incidencias, procedencia y manifiestos. Las opciones 12 y 13 dan acceso a matriz y evidencias por paso. Desde el menú general, `6 → 9` abre matriz de 243 criterios, seguimiento y guías. [Guía de uso](GUIA_USO_CIRCUITOS.md)

## Reproducción y trazabilidad

La opción 15 conserva los flujos de reproducción archivados y pide exactamente `REPRODUCIR` antes de llamar al ejecutor. La prueba negativa volvió al menú de actividad con cero procesos y cero corridas. El usuario puede consultar o demostrar las 27 actividades con los resultados existentes. [Pruebas](REGISTRO_PRUEBAS.md) · [Registro de cambios](REGISTRO_CAMBIOS_VISOR.md)
