# Etapa 32D · Publicación del visor 3D SKY130A

El 4 de diciembre de 2026 GitHub Pages desplegó el visor 3D desde la raíz de `gh-pages`. El catálogo público reúne **27 actividades, 31 variantes y 30 GDSII únicos**. **`v1.0.0` es la versión académica de referencia**. [Visor público](https://leonardo-deleon.github.io/sky130a-cmos-circuit-design/) · [Release académica](https://github.com/Leonardo-DeLeon/sky130a-cmos-circuit-design/releases/tag/v1.0.0)

## Historial de la publicación

| Referencia | Commit |
| --- | --- |
| Revisión 3D aprobada | [`b911da4604f2b76c594905fed2e273a6fe344ba0`](https://github.com/Leonardo-DeLeon/sky130a-cmos-circuit-design/commit/b911da4604f2b76c594905fed2e273a6fe344ba0) |
| Integración en `main` desde `feature/web-layout-3d` | [`6265a4e66d6f2b9a63c3f7646675934ff11b9a18`](https://github.com/Leonardo-DeLeon/sky130a-cmos-circuit-design/commit/6265a4e66d6f2b9a63c3f7646675934ff11b9a18) |
| Fuente de GitHub Pages | [`9c6589a16ce00d80c672723d93da7d739febfadb`](https://github.com/Leonardo-DeLeon/sky130a-cmos-circuit-design/commit/9c6589a16ce00d80c672723d93da7d739febfadb) |
| Sitio anterior, padre directo de `gh-pages` | [`1e2ffa3a88f1e9d515d58efedcda11cc927be6e3`](https://github.com/Leonardo-DeLeon/sky130a-cmos-circuit-design/commit/1e2ffa3a88f1e9d515d58efedcda11cc927be6e3) |
| `main` antes de la integración | [`78e0e5c5909faffda8e74cbbabb8df87a0c474e8`](https://github.com/Leonardo-DeLeon/sky130a-cmos-circuit-design/commit/78e0e5c5909faffda8e74cbbabb8df87a0c474e8) |
| Etiqueta y Release académica `v1.0.0` | [`78bb686c97c01d7411e6e124a90603aa95e89d85`](https://github.com/Leonardo-DeLeon/sky130a-cmos-circuit-design/releases/tag/v1.0.0) |

Las referencias avanzaron con pushes normales. El padre directo de la actualización de `gh-pages` conserva la versión anterior del sitio y permite revertir el despliegue mediante un nuevo commit. El commit de cierre incorpora este informe, las capturas públicas y su manifiesto a `main` y a la rama de desarrollo.

## Validación desde la URL pública

| Comprobación | Resultado y evidencia |
| --- | --- |
| GitHub Actions | La corrida `47444776761` del commit de `gh-pages` terminó con `success` en `build`, `report-build-status` y `deploy`. [Corrida](https://github.com/Leonardo-DeLeon/sky130a-cmos-circuit-design/actions/runs/47444776761) · [Registro](validacion/etapa32d/GITHUB_ACTIONS.json) |
| Integridad HTTP | La portada y **616 recursos** devolvieron HTTP 200 y coincidieron byte por byte con la copia de `gh-pages`. El cotejo abarcó el manifiesto, los módulos, los datos, los 30 GDSII, las 34 vistas esquemáticas, las 149 gráficas y las descargas. [Cotejo HTTP](validacion/etapa32d/HTTP_PUBLICO.log) · [Manifiesto público](https://leonardo-deleon.github.io/sky130a-cmos-circuit-design/SHA256SUMS.txt) |
| Layout 2D y fichas | Edge recorrió las 31 variantes y comprobó encuadre, desplazamiento, zoom, capas, terminales y medición. Abrió esquemáticos y gráficas históricas y verificó descargas de GDSII, Xschem, DRC y LVS. Recargó los 27 enlaces directos de actividad y comprobó navegación, historial y enlace al GDSII compartido. [Regresión 2D](validacion/etapa32d/2d/NAVEGADOR.log) |
| Layout 3D | Edge cargó 32 vistas de celda correspondientes a los 30 GDSII únicos, además de la ficha del antecedente sin GDSII acreditado. En el inversor comprobó giro, zoom, desplazamiento, orientación y proyección, separación de capas, escala Z, visibilidad y opacidad, plano de corte invertible, selección geométrica por puntero y selección de terminales. El enlace directo del operacional de dos etapas abrió en una pestaña nueva y conservó la vista 3D al recargar. [Registro 3D](validacion/etapa32d/3d/NAVEGADOR_3D.json) · [Prueba de enlace y recuperación](validacion/etapa32d/3d/ENLACE_Y_WEBGL2.log) |
| Móvil y WebGL 2 | Emulación táctil de 390 px con catálogo accesible en 2D, giro y zoom táctil en 3D y sin desbordamiento horizontal. Al devolver un contexto WebGL 2 nulo, **Abrir Layout 2D** conservó la actividad, variante y celda del operacional. [Prueba de recuperación](validacion/etapa32d/3d/ENLACE_Y_WEBGL2.log) |
| Errores y procedencia | Las pruebas del visor terminaron sin errores HTTP ni excepciones de JavaScript. Ocho enlaces de procedencia y atribución devolvieron los bytes de la referencia académica. [Regresión 2D](validacion/etapa32d/2d/NAVEGADOR.log) · [Enlaces de procedencia](validacion/etapa32d/ENLACES_PROCEDENCIA.log) |

### Capturas del sitio público

| Inversor 3D isométrico | Inversor en vista explosionada |
| --- | --- |
| ![Inversor 3D nominal](validacion/etapa32d/3d/01_INV_isometrica.png) | ![Inversor 3D con las capas separadas](validacion/etapa32d/3d/02_INV_explosionada.png) |

- [Corte del inversor](validacion/etapa32d/3d/03_INV_corte.png) · [Contador síncrono 3D](validacion/etapa32d/3d/04_CONTADOR4_isometrica.png) · [Placa MIM del operacional](validacion/etapa32d/3d/05_OPAMP_placa_MIM.png) · [Inversor 3D en móvil](validacion/etapa32d/3d/06_INV_movil.png) · [Recuperación sin WebGL 2](validacion/etapa32d/3d/07_OPAMP_sin_webgl2.png)
- [Inversor 2D](validacion/etapa32d/2d/01_INV.png) · [Esquemático NAND2](validacion/etapa32d/2d/09_NAND2_esquematico.png) · [Gráfica histórica del operacional](validacion/etapa32d/2d/10_OPAMP_2STAGE_resultados.png) · [Inversor 2D en móvil](validacion/etapa32d/2d/12_INV_movil.png)

## Integridad, privacidad y atribución

- Las 640 huellas de la Etapa 32A/B/C coincidieron con el commit aprobado. El ZIP revisado superó el cotejo SHA-256 y el CRC de sus 19 entradas. El manifiesto académico verificó sus 4598 entradas en una extracción de `78bb686`. Se cotejaron los archivos de diseño, simulación y verificación con el árbol previo de `main` y se comprobó la identidad del contenido original de los GDSII. Los metadatos de la Release `v1.0.0` coincidieron antes y después. [Manifiesto revisado](../05_Manifiestos/SHA256SUMS_ETAPA_32ABC.txt) · [Manifiesto de cierre](../05_Manifiestos/SHA256SUMS_ETAPA_32D.txt)
- La revisión de privacidad abarcó scripts, JSON, informes, registros y capturas. Las capturas se revisaron visualmente y por bloques PNG. La copia estática conserva el inventario de recursos del visor y los JSON con rutas relativas. El registro 3D guarda el recuento de inyecciones del equipo de prueba que se bloquearon durante la navegación. Las simulaciones y las exportaciones geométricas existentes se reutilizaron para la publicación.
- La atribución de colores y nombres de capa a Mabrains LLC se conserva bajo Apache 2.0. Las huellas y atribuciones de XSection, la macro 2.5D de KLayout, la tecnología Magic y las fuentes documentales de SkyWater figuran en la definición de la pila. Se cotejaron las tres huellas locales del PDK. [Créditos públicos](https://leonardo-deleon.github.io/sky130a-cmos-circuit-design/creditos.html) · [Pila y fuentes](etapa32abc/PILA_TECNOLOGICA.md)

## Limitaciones

- El perfil XSection extruye las huellas GDSII en alturas nominales. Los pozos y la difusión usan profundidades aproximadas. La topografía de fabricación, la difusión lateral, el dieléctrico completo y las tolerancias quedan fuera del modelo didáctico. Los cortes están abiertos y la separación de capas y la escala Z sirven para inspección visual. [Criterios geométricos](etapa32abc/VALIDACION_GEOMETRICA.md)
- El antecedente de operacional de una etapa conserva su evidencia esquemática. Su visualización 3D requiere un GDSII acreditado. La revisión definitiva de dos etapas ofrece las dos vistas. [Antecedente](https://leonardo-deleon.github.io/sky130a-cmos-circuit-design/#32/0/0/layout3d) · [Revisión definitiva](https://leonardo-deleon.github.io/sky130a-cmos-circuit-design/#32/1/0/layout3d)
- Las pruebas usaron Edge 158 en escritorio y emulación móvil. Quedan fuera de la cobertura los dispositivos físicos y otros navegadores y controladores gráficos.
