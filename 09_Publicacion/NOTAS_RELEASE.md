# SKY130A CMOS Circuit Design · Edición académica R2

**Tag previsto** `v1.0.0`

La copia navegable de R2 reúne 27 diseños CMOS SKY130A, 38 testbenches interactivos, 88 paneles de gráficas y 177 copias corregidas de 41 símbolos Xschem. Incluye evidencia pre-layout y post-layout, DRC, LVS, GDSII, documentación y el visor `circuitos`. Los resultados corresponden a las condiciones académicas de las revisiones ensayadas. [Inventario de actividades](https://github.com/Leonardo-DeLeon/sky130a-cmos-circuit-design/blob/v1.0.0/04_Documentacion/INVENTARIO.md) · [Limitaciones técnicas](https://github.com/Leonardo-DeLeon/sky130a-cmos-circuit-design/blob/v1.0.0/04_Documentacion/LIMITACIONES_TECNICAS.md)

## Descarga y verificación

En la sección **Assets**, descarga **Source code (zip)** o **Source code (tar.gz)**. GitHub genera ambos archivos a partir de la etiqueta `v1.0.0`. Necesitas acceso al repositorio privado.

Extrae el archivo en una carpeta nueva y ejecuta este comando desde la raíz extraída.

~~~bash
sha256sum --strict --quiet -c 05_Manifiestos/SHA256SUMS_PUBLICACION.txt
~~~

Después de configurar el PDK y las herramientas, ejecuta `./circuitos --comprobar`. [Guía de instalación](https://github.com/Leonardo-DeLeon/sky130a-cmos-circuit-design/blob/v1.0.0/04_Documentacion/GUIA_INSTALACION_SKY130A.md)
