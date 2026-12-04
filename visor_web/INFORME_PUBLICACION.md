# Etapas 30C y 30D · Publicación del visor SKY130A

[Visor interactivo de circuitos SKY130A](https://leonardo-deleon.github.io/sky130a-cmos-circuit-design/)

GitHub Pages sirve la raíz de la rama `gh-pages` mediante **Deploy from a branch**. La corrida **47245324649** terminó con éxito en `build`, `report-build-status` y `deploy`. [Resultado en GitHub Actions](https://github.com/Leonardo-DeLeon/sky130a-cmos-circuit-design/actions/runs/47245324649) · [Registro del despliegue](validacion/pages_publico/GITHUB_ACTIONS.log)

| Referencia | Commit |
|---|---|
| Desarrollo integrado en `main` | [`3d63f764b23b1b16f594270566af3ea432cc1522`](https://github.com/Leonardo-DeLeon/sky130a-cmos-circuit-design/commit/3d63f764b23b1b16f594270566af3ea432cc1522) |
| Fuente de GitHub Pages | [`1e2ffa3a88f1e9d515d58efedcda11cc927be6e3`](https://github.com/Leonardo-DeLeon/sky130a-cmos-circuit-design/commit/1e2ffa3a88f1e9d515d58efedcda11cc927be6e3) |
| Base académica y etiqueta `v1.0.0` | [`78bb686c97c01d7411e6e124a90603aa95e89d85`](https://github.com/Leonardo-DeLeon/sky130a-cmos-circuit-design/releases/tag/v1.0.0) |

## Validación pública

- Desde la URL de Pages se cotejaron la página de entrada y **612 recursos HTTP** con los bytes exactos de `gh-pages`. El cotejo incluye los JSON, JavaScript, CSS, 30 layouts GDSII únicos, 34 vistas esquemáticas, 149 gráficas históricas y las descargas de evidencias. [Cotejo HTTP](validacion/pages_publico/HTTP_PUBLICO.log)
- Edge 158 abrió las **27 actividades** desde enlaces directos tras recargar y recorrió las **31 variantes** en las vistas de layout, esquemático, resultados y procedencia. Se probaron búsqueda, historial, capas, terminales, zoom, desplazamiento, ajuste, restablecimiento y la herramienta de medición. En el inversor, el ensayo dio **1.077902 µm** entre los dos puntos, de acuerdo con la escala y la rejilla GDSII. La ejecución terminó sin errores HTTP ni JavaScript. El ancho móvil se verificó con una vista emulada de 390 px. [Registro de Edge](validacion/pages_publico/NAVEGADOR.log)
- Ocho enlaces de procedencia y atribución fijados al commit académico devolvieron HTTP 200 y las huellas esperadas. La muestra abarca GDSII, Xschem, registros DRC y LVS, informe, mapa de capas y avisos de licencia. [Enlaces comprobados](validacion/pages_publico/ENLACES_PUBLICOS.log)

### Capturas del sitio público

- Layouts de [INV](validacion/pages_publico/01_INV.png), [NAND2](validacion/pages_publico/02_NAND2.png), [Full Adder](validacion/pages_publico/03_FULL_ADDER.png), [contador síncrono](validacion/pages_publico/04_CONTADOR4.png), [espejo de corriente](validacion/pages_publico/05_ESPEJO_NMOS.png), [operacional de dos etapas](validacion/pages_publico/06_OPAMP_2STAGE.png) y [RING5](validacion/pages_publico/07_RING5.png).
- [Medición](validacion/pages_publico/08_INV_medicion.png), [esquemático](validacion/pages_publico/09_NAND2_esquematico.png), [gráfica histórica](validacion/pages_publico/10_OPAMP_2STAGE_resultados.png), [procedencia](validacion/pages_publico/11_ESPEJO_procedencia.png) y [vista móvil](validacion/pages_publico/12_INV_movil.png).

## Privacidad e integridad

La publicación utiliza la rama anonimizada de 30B. Se revisaron visualmente las capturas públicas y se comprobaron sus metadatos. El PDF docente y los respaldos se conservan fuera del sitio. Las atribuciones y la licencia de las capas figuran en [Créditos y licencias](https://leonardo-deleon.github.io/sky130a-cmos-circuit-design/creditos.html). [Informe de prepublicación](PREPUBLICACION.md) · [Registro de privacidad](validacion/PRIVACIDAD_PAGES.log)

Los 604 archivos de datos web conservan los bytes validados en 30A. Los archivos académicos se cotejaron contra sus huellas de v1.0.0 para comprobar la integridad del árbol original. El manifiesto académico se conserva como referencia de esa Release. El README actualizado y el conjunto del visor se verifican con el [manifiesto de la etapa 30D](../05_Manifiestos/SHA256SUMS_ETAPA_30D.txt) y el [manifiesto del visor](SHA256SUMS.txt).

Las gráficas muestran resultados históricos. El informe HTML del operacional de una etapa se ofrece como archivo original. Sus gráficas acreditadas también se consultan en la ficha del visor.
