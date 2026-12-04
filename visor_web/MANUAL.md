# Manual del visor web SKY130A

## Abrir en tu equipo

Desde la raíz del repositorio en Linux o WSL, ejecuta el siguiente comando y abre [http://127.0.0.1:8000/](http://127.0.0.1:8000/) en un navegador moderno.

```bash
python3 -m http.server 8000 --bind 127.0.0.1 --directory visor_web
```

La consulta funciona sin Internet con el contenido ya exportado. Se sirve por HTTP local para que el navegador pueda leer los archivos JSON. Cierra el servidor con Ctrl+C.

## Consultar una actividad

1. Selecciona una de las 27 actividades en el catálogo. La búsqueda acepta número, nombre, código y variantes. En pantalla estrecha, abre el catálogo con el botón de menú.
2. Si aparece el selector **Variante**, puedes pasar a una implementación didáctica o subcelda. En MUX4 y DEC38, el selector del plano permite abrir también el GDSII de la subcelda acreditada.
3. En **Layout**, arrastra para desplazar. Usa la rueda, los botones **+** y **−**, o dos dedos en una pantalla táctil para ampliar. **Ajustar a pantalla** conserva la selección de capas. **Restablecer vista** vuelve al encuadre inicial y activa las capas y terminales.
4. Usa la lista **Capas SKY130A** para cambiar la visibilidad de un par GDSII capa/datatype. El control **Terminales verificados** gobierna las etiquetas de puertos del top. El pie del plano muestra el zoom relativo al encuadre inicial y la barra indica la escala en µm.
5. Pulsa el botón de la regla y marca dos puntos. La lectura entrega longitud euclidiana y componentes Δx y Δy, redondeando cada punto a la rejilla GDSII. Un tercer clic empieza otra medición. Con el plano enfocado, las flechas permiten desplazar, **F** ajusta, **0** restablece, **M** activa la regla y **Esc** sale de ella. Con la regla activa, **Enter** selecciona el punto en el centro del plano.
6. **Esquemático** permite abrir una vista Xschem y descargar su archivo `.sch`. **Resultados** muestra gráficas históricas y permite abrir las tablas de medidas y sus informes. **Procedencia** reúne las rutas originales, huellas SHA-256 y registros de verificación de la revisión.

La selección queda en la dirección del navegador. Por ejemplo, [actividad 33 en Layout](http://127.0.0.1:8000/#33/0/0/layout).

## Regenerar y cotejar

Estas operaciones son para mantenimiento. Usan Xschem solo para exportar vistas esquemáticas faltantes y la API de KLayout para leer el GDSII. Consulta la [guía de instalación](../04_Documentacion/GUIA_INSTALACION_SKY130A.md) para elegir intérprete y herramientas. El intérprete probado usa CPython 3.13 y KLayout 0.30.14.

```bash
export PDK=sky130A
export PDK_ROOT=/usr/local/share/pdk
"$SKY130_KLAYOUT_PYTHON" visor_web/scripts/exportar.py
"$SKY130_KLAYOUT_PYTHON" visor_web/scripts/validar_apartado_fisico.py
sha256sum --quiet -c visor_web/SHA256SUMS.txt
```

Selecciona el intérprete mediante `SKY130_KLAYOUT_PYTHON` conforme a la guía de instalación. Puedes pasar `--output` al exportador y `--datos` al validador para trabajar sobre una salida nueva. La regeneración puede producir SVG distintos por versión de Xschem. Vuelve a cotejar los recursos y a generar el manifiesto con `python3 visor_web/scripts/inventariar.py` tras aceptar cualquier actualización del visor.

`scripts/probar_navegador.mjs` automatiza las pruebas de pantalla sobre una pestaña en blanco en un Chromium con Chrome DevTools Protocol y un perfil de prueba. Usa Node.js con `WebSocket` integrado y acepta la URL del visor, el directorio de capturas y la URL del puerto de depuración como argumentos.

```bash
node visor_web/scripts/probar_navegador.mjs http://127.0.0.1:8000/ visor_web/validacion http://127.0.0.1:9380
```

## Atribución de capas

Los nombres y colores de capa derivan de `sky130A.lyp`, copyright 2022 Mabrains LLC, bajo Apache 2.0. [Archivo de capas](../07_Entorno/Capas/sky130A.lyp) · [Texto de la licencia Apache 2.0](../09_Publicacion/Licencias/Apache-2.0.txt)
