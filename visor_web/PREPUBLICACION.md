# Validación previa a la publicación del visor

GitHub confirma que el repositorio es público y que la rama predeterminada es `main`. El HEAD del repositorio, `main` y la etiqueta remota `v1.0.0` apuntan a `78bb686c97c01d7411e6e124a90603aa95e89d85`. La Release correspondiente está publicada con ese commit. Antes de la aprobación, Pages aparece desactivado y su URL devuelve HTTP 404. [Release v1.0.0](https://github.com/Leonardo-DeLeon/sky130a-cmos-circuit-design/releases/tag/v1.0.0)

## Privacidad e integridad

Se revisaron los archivos añadidos al proyecto, incluidos JSON, SVG, HTML, manuales, scripts, registros y capturas. Se quitaron tres rutas personales del manual y del registro de integridad. Los registros de navegador conservan los resultados y omiten el identificador del software de protección local y la cadena completa del navegador.

La revisión inspeccionó patrones de rutas y credenciales, metadatos textuales de PNG, referencias SVG, contenido HTML y capturas. Los 568 orígenes registrados se verificaron en el árbol del commit académico. El sitio lleva los créditos de Mabrains LLC, el texto Apache 2.0 y los enlaces de origen fijados al commit académico. El contenido de Pages se limita a la interfaz, los datos de consulta, los créditos, la licencia y el manifiesto del sitio.

Las 4598 entradas del manifiesto académico coinciden por SHA-256. Los 604 archivos de datos web coinciden byte por byte con 30A, incluidos los 30 JSON de geometría. Se conservaron 27 actividades, 31 fichas de variantes, 34 vistas esquemáticas, 149 gráficas históricas y 545 activos deduplicados. La preparación copió los datos existentes.

El commit revisado en 30A, `df637dbde27603ee49098f7bde5b51f2e57aa4b3`, se conserva en una referencia local. La rama preparada parte directamente del commit académico e incorpora la versión anonimizada del visor. [Manifiesto del visor](SHA256SUMS.txt) · [Registro de privacidad](validacion/PRIVACIDAD_PAGES.log)

## Candidato de GitHub Pages

- `feature/web-layout-viewer` contiene la interfaz, los recursos, las comprobaciones y la documentación.
- `gh-pages` parte de un commit raíz independiente e incluye `.nojekyll`. El candidato tiene **613 archivos y 30 073 980 bytes** (28.68 MiB), incluido su manifiesto.
- Se comprobó la página de entrada y las respuestas de 612 recursos HTTP en `/sky130a-cmos-circuit-design/`, incluidos los JSON, CSS, JavaScript, gráficos, descargas y licencia. El navegador abrió las 27 actividades por enlace directo tras recargar y recorrió las 31 fichas de variantes. Se probaron la escala, zoom, desplazamiento, capas, terminales, regla, navegación y vista móvil. [Cotejo HTTP](validacion/HTTP_PAGES_LOCAL.log) · [Registro de navegador](validacion/NAVEGADOR_PAGES_LOCAL.log)
- El informe HTML compuesto de la variante de una etapa se ofrece como descarga del original y conserva sus rutas relativas de archivo. La ficha del visor incluye aparte las gráficas acreditadas de esa variante y los enlaces de procedencia al repositorio.

La prueba descrita corresponde al entorno local. La publicación, la comprobación de Actions, las capturas del sitio público y la integración en `main` siguen a la aprobación. [Procedimiento de publicación](PROPUESTA_GITHUB_PAGES.md)
