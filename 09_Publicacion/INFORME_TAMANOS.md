# Informe de tamaños

R2 contiene **4579 archivos** y **1.444.041.586 bytes** extraídos (1.377,15 MiB). El ZIP original ocupa **397.252.533 bytes** (378,85 MiB). El inventario registra el tamaño, clasificación, SHA-256 y tratamiento de cada miembro. [Inventario R2](INVENTARIO_R2.csv)

| Umbral por archivo | Cantidad | Resultado |
|---|---:|---|
| Mayor de 25 MiB | 12 | Tablas transitorias TSV de FA, DEC38 y RCA4. |
| Mayor de 50 MiB | 0 | El mayor es `FA_pre_tran.tsv`, empatado con `FA_post_tran.tsv`, con 42.709.887 bytes (40,73 MiB). |
| De 100 MiB o más | 0 | Los diseños y datos caben por archivo en Git convencional. |

El [detalle de los 12 TSV](ARCHIVOS_MAYORES_25_MiB.csv) conserva los nombres y tamaños exactos. El mayor valor por carpeta de evidencia figura en las correspondientes filas del inventario.

- **RAW** · 115 archivos, 112.760.874 bytes. Todos se conservan. En 61 se anonimizaron rutas en el campo `Title`, con el resto de los bytes idénticos.
- **CSV y TSV** · 749 archivos, 1.220.950.872 bytes. Se conservan las series completas.
- **Binarios** · 248 en R2, 158.922.158 bytes. Incluyen RAW, GDSII, PNG, gzip y tres copias del PDF docente.
- **Redundancia exacta** · 753 grupos SHA-256 con 1485 ocurrencias adicionales, equivalentes a 39.643.217 bytes nominales. Se mantienen las rutas de revisiones y evidencias. Git puede reutilizar el objeto blob de archivos con contenido idéntico. [Grupos por SHA-256](DUPLICADOS_R2.csv)

## Criterios de hospedaje

Se usaron como referencias de dimensionamiento 25 MiB por archivo en la interfaz web, aviso de GitHub al superar 50 MiB, rechazo por encima de 100 MiB, 2 GiB por push y menos de 2 GiB por asset de Release. La comprobación de vigencia quedó aplazada por el trabajo sin red. El plan prevé validarla en la documentación oficial antes del primer envío. [Archivos grandes](https://docs.github.com/en/repositories/working-with-files/managing-large-files/about-large-files-on-github) · [Límites de repositorio](https://docs.github.com/en/repositories/creating-and-managing-repositories/repository-limits) · [Releases](https://docs.github.com/en/repositories/releasing-projects-on-github/about-releases)

La preparación conserva los datos pesados en Git convencional. El ZIP R2 queda como adjunto previsto y se descarga por separado. Las exclusiones de la copia se deben al tratamiento del material docente y al reemplazo del manifiesto global por el sello de esta publicación. [Plan de publicación](PLAN_PUBLICACION.md)
