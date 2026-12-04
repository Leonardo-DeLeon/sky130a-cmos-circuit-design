# Propuesta de publicación de la Etapa 32A/B/C

La revisión se prepara desde `feature/web-layout-3d`, basada en `78e0e5c5909faffda8e74cbbabb8df87a0c474e8`. El [manual local](MANUAL_CONTROLES.md) abre la actividad 01. Las capturas proceden de esa revisión estática en Edge.

## Preparación y comprobación locales

Desde la raíz del repositorio, usa un destino nuevo y fechado para la copia estática.

~~~bash
dest="02_Simulaciones/Corridas/Etapa32ABC_$(date -u +%Y%m%dT%H%M%SZ)/http"
python3 -B visor_web/scripts/preparar_pages.py "$dest/sky130a-cmos-circuit-design"
python3 -m http.server 8000 --bind 127.0.0.1 --directory "$dest"
~~~

Con el servidor activo, abre [la ruta local equivalente a GitHub Pages](http://127.0.0.1:8000/sky130a-cmos-circuit-design/#01/0/0/layout3d). En otra terminal, ejecuta el cotejo HTTP con la misma ruta `dest`.

~~~bash
python3 -B visor_web/scripts/preparar_pages.py "$dest/sky130a-cmos-circuit-design" \
  --verificar-url http://127.0.0.1:8000/sky130a-cmos-circuit-design/
~~~

La preparación genera `.nojekyll` y un SHA-256 de la copia estática. El manifiesto independiente del repositorio incluye los archivos de la etapa y los datos heredados que utiliza. Los enlaces de pestaña existentes conservan `/layout`. Las vistas nuevas usan `/layout3d`, por ejemplo `#32/1/0/layout3d` para el operacional de dos etapas.

## Publicación sujeta a aprobación

1. Revisar localmente el modelo nominal, la separación, el corte y las restricciones de la variante 32.
2. Una vez aprobada esta revisión, llevar el código a la rama principal por el flujo habitual y validar la copia estática en una rama temporal de publicación.
3. Actualizar la rama de GitHub Pages a partir de esa copia y repetir el cotejo de URL, enlaces y carga de módulos con WebGL 2.
4. Si se requiere revertir el sitio, la referencia de Pages anterior a esta etapa es `1e2ffa3a88f1e9d515d58efedcda11cc927be6e3`.

Referencias locales iniciales registradas para la revisión en `05_Manifiestos`. URL prevista para el sitio tras la aprobación. [Visor en GitHub Pages](https://leonardo-deleon.github.io/sky130a-cmos-circuit-design/)
