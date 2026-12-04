# Etapa 30A · Validación del visor web SKY130A

La entrega cubre las **27 actividades oficiales**, sus **31 fichas de variante** y **30 GDSII únicos**. Se verificaron las actividades 01–20 y 27–33 contra el PDF docente y el catálogo `06_Visor_Circuitos/catalogo.json`. La base académica es el commit `78bb686c97c01d7411e6e124a90603aa95e89d85`, indicado para v1.0.0, en la rama local `feature/web-layout-viewer`.

El PDF se consultó desde `SKY130A/04_Documentacion`, cotejado con SHA-256 `bbdde7a0815a6c6e3df0b8aeac725788554c836102cd0115417d5423d5420fa7`. La vista local de `ttgf-stepper-motor-controller` del Bootcamp se encontró en `stepper_bootcamp/results/asic/experiments/stage6d_bootcamp/site`. Sirvió como referencia para presentar flujos, huellas y procedencia. Su interacción dependía de visores externos. El renderizado de esta etapa usa Canvas y geometrías preparadas localmente.

## Cotejo físico y procedencia

- KLayout **0.30.14** leyó los GDSII definitivos y didácticos seleccionados por el catálogo. Las **32 referencias** a GDSII coinciden por SHA-256 con el manifiesto histórico. El mismo recurso INV sirve a las actividades 01 y 27. PREDEC_AB se reutiliza entre la vista de decodificador y su ficha de subcelda en la actividad 11.
- La rejilla de los 30 GDSII es **0.001 µm/DBU**. Se reconstruyó en KLayout cada JSON exportado y se compararon los nombres de celda, instancias, traslaciones, cajas envolventes, 13 613 formas locales y 571 textos GDSII. Las 161 instancias locales del corpus usan traslación. La exportación conserva también los campos de rotación, reflexión, magnificación y arrays.
- Se calculó el XOR geométrico por capa/datatype, por top y con la jerarquía aplicada. Todas las regiones de diferencia quedaron vacías. Se cotejaron 30 referencias con el registro KLayout de la Etapa 26. Las variantes XOR2 con NAND y CS_AMP se comprobaron directamente contra sus GDSII acreditados.
- Los 32 pares capa/datatype presentes en el corpus usan los nombres y colores del mapa SKY130A `sky130A.lyp` de `PDK_ROOT`. La copia acreditada y el PDK local comparten el SHA-256 `dd71d4d404bef41c040f02511023fb1f6891000fb87decc635ddc285b25bf041`. El visor usa sus colores de marco y relleno con opacidad para mostrar capas superpuestas. Los patrones de tramado de KLayout no se aplican en Canvas.
- Se confirmaron 196 etiquetas externas en las 30 geometrías únicas. Cada etiqueta visible proviene del texto GDSII del top y coincide en nombre, material y posición con un puerto declarado de la celda Magic acreditada. Los demás textos quedan registrados en la exportación.
- Los estados DRC y LVS se leen de los registros históricos. Las 30 geometrías tienen conteos DRC registrados en cero y coincidencia LVS única para su alcance acreditado. La procedencia distingue registros del layout Magic y del GDSII reimportado cuando existe esa evidencia. Esta validación web cotejó la geometría contra el stream original y consultó los registros DRC/LVS existentes.

[Cotejo por GDSII](validacion/COTEJO_GDS.csv) · [Procedencia y relaciones](datos/procedencia.json)

## Esquemáticos y resultados

Se incluyeron 34 vistas esquemáticas únicas. Se reutilizaron 10 SVG archivados y se exportaron 24 vistas desde el `.sch` acreditado con Xschem **3.4.8RC**. El visor pone a disposición 149 gráficas históricas únicas y los archivos de medidas, limitaciones e informes del catálogo. Los archivos de medidas conservan sus unidades, casos y formatos originales. Los activos archivados se copiaron por contenido y se cotejaron con el manifiesto académico. KLayout y Xschem se usaron localmente durante la preparación. La etapa consistió en exportación y consulta de evidencias, sin nuevas simulaciones.

PREDEC_AB tiene evidencia física y esquemática como subcelda del decodificador. Su ficha señala que el catálogo carece de una gráfica eléctrica independiente. El antecedente del operacional de una etapa presenta la caracterización del esquemático y su alcance didáctico. La revisión de dos etapas aporta el GDSII definitivo y los registros físicos de la actividad 32.

## Pruebas visuales

Edge **158**, mediante Chromium local, recorrió las **27 actividades** y sus **31 variantes**. Se comprobó la carga selectiva inicial y la visita a Layout, Esquemático, Resultados y Procedencia. Se verificaron los selectores de celdas GDSII, las lecturas históricas, búsqueda, navegación por teclado, historial de enlaces y una vista móvil de 390 px. En INV se comparó el plano tras zoom, desplazamiento, ajuste, activación de capas, desactivación de terminales y restablecimiento. Se midió una separación de **1.077902 µm**, con **Δx 0.948 µm** y **Δy 0.513 µm**, de acuerdo con la escala esperada y la rejilla.

En la sesión de prueba se bloquearon las solicitudes fuera de la dirección local. El antivirus del equipo intentó insertar su propio script en la página y el navegador interceptó esa solicitud antes de enviarla. Los recursos del visor se solicitaron solo a la dirección local.

| Actividad | Celda superior | Envolvente GDSII, µm | Capas | Celdas | Captura |
|---|---|---:|---:|---:|---|
| 01 | INV | 1.735 × 3 | 15 | 1 | [Layout](validacion/01_INV.png) |
| 02 | NAND2 | 8 × 9.525 | 15 | 1 | [Layout](validacion/02_NAND2.png) |
| 13 | FULL_ADDER | 223.01 × 38.28 | 26 | 5 | [Layout](validacion/03_FULL_ADDER.png) |
| 20 | CONTADOR4 | 242.99 × 228.925 | 31 | 9 | [Layout](validacion/04_CONTADOR4.png) |
| 30 | espejo_corriente | 11.25 × 6.1 | 12 | 1 | [Layout](validacion/05_ESPEJO_NMOS.png) |
| 32 | OPAMP_2STAGE | 96.475 × 47.7 | 20 | 1 | [Layout](validacion/06_OPAMP_2STAGE.png) |
| 33 | RING5 | 13.82 × 4.175 | 20 | 2 | [Layout](validacion/07_RING5.png) |

Las otras cinco capturas cubren medición, esquemático, gráfica, procedencia y presentación móvil. [Registro de navegador](validacion/NAVEGADOR.log)

## Integridad y tamaño

El cotejo SHA-256 del manifiesto de publicación histórico pasó para **4598** registros. El árbol histórico coincide con el commit académico y `main` conserva ese commit. La referencia `v1.0.0` no existía como etiqueta local en esta copia, por lo que se usó directamente el commit indicado. La aplicación web es un árbol adicional en la rama de la etapa.

El conjunto de datos web ocupa aproximadamente **30 MB**, con **545 activos** deduplicados. El catálogo carga una ficha de actividad y, en la pestaña Layout, un archivo de geometría. La pestaña de resultados carga la gráfica seleccionada y un documento de texto solo se solicita al elegir su vista previa. El ZIP de la etapa lleva las capturas y registros de validación. Los GDSII y la aplicación completa se consultan en el repositorio local.

[Verificación de originales](validacion/ORIGINALES.log) · [Inventario de recursos](validacion/INVENTARIO_RECURSOS.csv) · [Tamaños por grupo](validacion/TAMANOS.csv) · [Manifiesto del visor](SHA256SUMS.txt) · [Propuesta de publicación](PROPUESTA_GITHUB_PAGES.md)
