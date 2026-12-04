# Manual del visor web SKY130A

El catálogo reúne las 27 actividades y 31 variantes de **`v1.0.0`, la versión académica de referencia**. Cada ficha reúne las vistas y evidencias de la revisión que identifica. [Visor público](https://leonardo-deleon.github.io/sky130a-cmos-circuit-design/) · [Release `v1.0.0`](https://github.com/Leonardo-DeLeon/sky130a-cmos-circuit-design/releases/tag/v1.0.0)

## Abrir en tu equipo

Desde la raíz del repositorio en Linux o WSL, ejecuta el siguiente comando y abre [http://127.0.0.1:8000/](http://127.0.0.1:8000/) en un navegador moderno.

```bash
python3 -m http.server 8000 --bind 127.0.0.1 --directory visor_web
```

La consulta funciona sin Internet con el contenido ya exportado. Se sirve por HTTP local para que el navegador pueda leer los archivos JSON. Cierra el servidor con Ctrl+C.

## Consultar una actividad

1. Selecciona una de las 27 actividades en el catálogo. La búsqueda acepta número, nombre, código y variantes. En pantalla estrecha, abre el catálogo con el botón de menú.
2. Si aparece el selector **Variante**, puedes pasar a una implementación didáctica o subcelda. En MUX4 y DEC38, el selector del plano permite abrir también el GDSII de la subcelda acreditada.
3. En **Layout 2D**, arrastra para desplazar. Usa la rueda, los botones **+** y **−**, o dos dedos en una pantalla táctil para ampliar. **Ajustar a pantalla** conserva la selección de capas. **Restablecer vista** vuelve al encuadre inicial y activa las capas y terminales.
4. Usa la lista **Capas SKY130A** para cambiar la visibilidad de un par GDSII capa/datatype. El control **Terminales verificados** gobierna las etiquetas de puertos del top. El pie del plano muestra el zoom relativo al encuadre inicial y la barra indica la escala en µm.
5. Pulsa el botón de la regla y marca dos puntos. La lectura entrega longitud euclidiana y componentes Δx y Δy, redondeando cada punto a la rejilla GDSII. Un tercer clic empieza otra medición. Con el plano enfocado, las flechas permiten desplazar, **F** ajusta, **0** restablece, **M** activa la regla y **Esc** sale de ella. Con la regla activa, **Enter** selecciona el punto en el centro del plano.
6. **Esquemático** permite abrir una vista Xschem y descargar su archivo `.sch`. **Resultados** muestra gráficas históricas y permite abrir las tablas de medidas y sus informes. **Procedencia** reúne las rutas originales, huellas SHA-256 y registros de verificación de la revisión.

La selección queda en la dirección del navegador. `/layout` abre la vista 2D y `/layout3d` abre la vista 3D. [Actividad 33 en Layout 2D](https://leonardo-deleon.github.io/sky130a-cmos-circuit-design/#33/0/0/layout) · [Inversor en Layout 3D](https://leonardo-deleon.github.io/sky130a-cmos-circuit-design/#01/0/0/layout3d)

## Explorar Layout 3D

**Layout 3D** requiere un navegador y un controlador gráfico compatibles con **WebGL 2**. Si el navegador no puede iniciar el contexto, pulsa **Abrir Layout 2D** para consultar la misma actividad, variante y celda.

- **Girar, ampliar y desplazar.** Arrastra para girar, usa la rueda o **+** y **−** para ampliar y arrastra con **Mayús** o con el botón secundario para desplazar. En pantalla táctil, gira con un dedo, desplaza con dos o separa y junta los dedos para cambiar el zoom. Los selectores incluyen vista isométrica, superior, frontal y lateral, con proyección ortográfica o en perspectiva.
- **Capas y transparencia.** Marca las capas visibles y ajusta la opacidad de cada una con su deslizador. **Solo** aísla una capa. **Terminales verificados** muestra los rótulos cotejados con los puertos Magic. Pulsa un rótulo para inspeccionarlo.
- **Vista explosionada.** Aumenta **Separación de capas** para separar los niveles en Z. **Escala Z** exagera las alturas de visualización. **Volver a nominal** restaura la separación a 0 % y la escala Z a ×1.
- **Plano de corte.** Actívalo, elige el eje X, Y o Z y desplaza el plano. **Invertir corte** alterna el lado visible. La sección queda abierta. En Z, la separación o la exageración convierten la posición del plano en un porcentaje visual.
- **Inspección geométrica.** Pulsa o toca una forma para seleccionarla. **Ver detalle** muestra su capa, función, ruta de instancia, caja XY original y cotas Z nominales disponibles. La caja describe la envolvente. Usa **Esc** para cerrar la selección. [Controles y atajos 3D](etapa32abc/MANUAL_CONTROLES.md)

| Inversor CMOS en vista isométrica | Inversor CMOS en vista explosionada |
| --- | --- |
| ![Inversor en Layout 3D con la pila nominal](validacion/etapa32d/3d/01_INV_isometrica.png) | ![Inversor en Layout 3D con la separación de capas activada](validacion/etapa32d/3d/02_INV_explosionada.png) |

### Alcance del perfil XSection

La vista 3D representa una extrusión didáctica de las huellas GDSII sobre un perfil vertical nominal basado en XSection. Usa la superficie del silicio como Z = 0 µm y conserva la rejilla XY original. Las profundidades de pozos y difusión son aproximaciones del modelo. Las máscaras de implante, pines y anotaciones se representan con contornos cuando carecen de espesor asignado. El modelo deja fuera la difusión lateral, la topografía de fabricación, el dieléctrico completo y las tolerancias del proceso. El plano de corte, la separación de capas y la escala Z son ayudas visuales. [Pila y fuentes tecnológicas](etapa32abc/PILA_TECNOLOGICA.md) · [Cotejo geométrico](etapa32abc/VALIDACION_GEOMETRICA.md)

## Regenerar y cotejar

El exportador toma las fichas, el catálogo y los criterios de la revisión académica `78bb686c97c01d7411e6e124a90603aa95e89d85`. Ejecuta estos comandos en un clon que tenga ese commit. Se usa Xschem para exportar vistas esquemáticas faltantes y la API de KLayout para leer el GDSII. El intérprete comprobado usa CPython 3.13 y KLayout 0.30.14. [Guía de instalación](../04_Documentacion/GUIA_INSTALACION_SKY130A.md)

```bash
export PDK=sky130A
export PDK_ROOT=/usr/local/share/pdk
salida="$(mktemp -d)"
"$SKY130_KLAYOUT_PYTHON" visor_web/scripts/exportar.py --output "$salida/datos"
"$SKY130_KLAYOUT_PYTHON" visor_web/scripts/validar_apartado_fisico.py --datos "$salida/datos" --csv "$salida/COTEJO_GDS.csv"
sha256sum --strict --quiet -c 05_Manifiestos/SHA256SUMS_ETAPA_32D.txt
```

Selecciona el intérprete mediante `SKY130_KLAYOUT_PYTHON` conforme a la guía de instalación. La regeneración puede producir SVG distintos por versión de Xschem. Ejecuta el cotejo SHA-256 desde la raíz del repositorio. El manifiesto histórico `visor_web/SHA256SUMS.txt` se verifica desde el commit de la Etapa 30D y el manifiesto de la Etapa 32A/B/C desde `b911da4`. [Publicación 3D](INFORME_PUBLICACION_ETAPA_32D.md) · [Publicación histórica](INFORME_PUBLICACION.md)

`scripts/probar_navegador.mjs` automatiza las pruebas de pantalla sobre una pestaña en blanco en un Chromium con Chrome DevTools Protocol y un perfil de prueba. Usa Node.js con `WebSocket` integrado y acepta la URL del visor, el directorio de capturas y la URL del puerto de depuración como argumentos.

```bash
node visor_web/scripts/probar_navegador.mjs http://127.0.0.1:8000/ visor_web/validacion http://127.0.0.1:9380
```

## Atribución de capas

Los nombres y colores de capa derivan de `sky130A.lyp`, copyright 2022 Mabrains LLC, bajo Apache 2.0. [Archivo de capas](../07_Entorno/Capas/sky130A.lyp) · [Texto de la licencia Apache 2.0](../09_Publicacion/Licencias/Apache-2.0.txt)
