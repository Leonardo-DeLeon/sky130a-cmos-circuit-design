# Plan de publicación en GitHub

1. Confirmar la identidad del autor del commit y comprobar el manifiesto, los objetos de Git y el alcance de privacidad de la copia navegable.
2. Asociar `origin` a `Leonardo-DeLeon/sky130a-cmos-circuit-design` y verificar con una cuenta autorizada la visibilidad privada, los permisos y las referencias del remoto. Cotejar los tamaños con los [límites de GitHub](https://docs.github.com/en/repositories/creating-and-managing-repositories/repository-limits).
3. Subir `main` mediante Git convencional con la autorización de la Etapa 29C/D. Cotejar el SHA de `refs/heads/main` en GitHub con el commit local.
4. Preparar la Release `v1.0.0` para el commit verificado y solicitar aprobación para publicarla. Usar los archivos **Source code (zip)** y **Source code (tar.gz)** que GitHub genera desde la etiqueta. [Notas de la versión](NOTAS_RELEASE.md) · [Documentación de GitHub](https://docs.github.com/en/repositories/releasing-projects-on-github/about-releases)
5. Tras la aprobación, cotejar la etiqueta con el commit verificado y comprobar el manifiesto SHA-256 desde las copias extraídas de ambos archivos.

El ZIP académico R2 original, su comprobante y el PDF docente quedan en el archivo local de la entrega. El [registro de validación](REGISTRO_VALIDACION.md) conserva sus huellas y el alcance del cotejo de la Etapa 29A/B.
