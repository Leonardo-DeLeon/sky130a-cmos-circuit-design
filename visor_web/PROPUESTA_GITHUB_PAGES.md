# Publicación del visor en GitHub Pages

## Copia estática

Desde la raíz del repositorio, prepara una carpeta vacía mediante `python3 visor_web/scripts/preparar_pages.py <directorio>`. El script copia los archivos de la interfaz y los datos verificados y añade `.nojekyll` y un manifiesto SHA-256. El sitio usa rutas relativas bajo `/sky130a-cmos-circuit-design/`. Los enlaces de procedencia y atribución apuntan al commit académico.

Para la prueba local, crea la copia dentro de una carpeta con el nombre del repositorio y sirve su directorio padre mediante HTTP. `scripts/probar_navegador.mjs` acepta la URL con el prefijo. `scripts/preparar_pages.py --verificar-url` comprueba las respuestas y bytes servidos para todo el paquete.

## Activación después de la aprobación

1. Publicar las ramas `feature/web-layout-viewer` y `gh-pages` mediante un push ordinario.
2. En GitHub, abrir **Settings → Pages → Build and deployment**. En **Source**, seleccionar **Deploy from a branch**. Elegir **gh-pages** y **/(root)** y pulsar **Save**.
3. Revisar en **Actions** que la compilación y el despliegue de Pages terminan correctamente. Abrir el sitio con un dispositivo de escritorio y un ancho móvil, y repetir el cotejo de enlaces, descargas e interacción.
4. Integrar la rama de desarrollo en `main` tras validar la publicación. Añadir el enlace del visor al README y conservar las referencias de la Release académica.

[Configuración de la fuente de publicación](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site) · [Documentación oficial de la API de Pages](https://docs.github.com/en/rest/pages/pages) · [Créditos y licencias](creditos.html)
