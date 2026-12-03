# Etapa 25B · Correcciones SKY130A

El paquete contiene los ocho bancos Xschem editables, dependencias específicas y corridas definitivas. Los archivos `TB_*.sch` de `Bancos/` son las entradas de los ensayos. Cada carpeta incluye el símbolo y esquemático del DUT, junto con sus subceldas. Los datos de RING5 de la Etapa 25A se identifican por ruta y SHA-256. Los CSV extensos de RING5 pertenecen a esa entrega.

- [Resumen ejecutivo](RESUMEN_EJECUTIVO_ETAPA25B.md)
- [Índice de evidencias](INDICE_EVIDENCIAS.md)
- [Correcciones y alcance eléctrico](INFORME_CORRECCIONES_ETAPA25B.md)
- [Registro de pruebas](REGISTRO_PRUEBAS.md)
- [Evaluación de RING5](INFORME_EVALUACION_RING5.md)
- [Matriz de cumplimiento](MATRIZ_CUMPLIMIENTO_ACTUALIZADA.csv)

## Uso en el proyecto

En `circuitos` elige la actividad y la opción 2 para abrir el testbench definitivo. La opción 1 abre el DUT y la 17, cuando aparece, abre el antecedente. En la opción 3, las ondas guardadas se pueden consultar con `display`, `plot v(Y)` o `asciiplot v(Y)`. Usa `v(Z)` para las compactas y `v(Y0)` a `v(Y7)` para DEC38. La opción 4 expone evidencia post-layout histórica. La reproducción del banco se identifica como Etapa 25B en la opción 15 y se ejecuta tras escribir `REPRODUCIR`.

## Uso desde una extracción

Se requiere Xschem, Ngspice y el PDK instalado en `/usr/local/share/pdk/sky130A` con los símbolos estándar de Xschem y los modelos SKY130A. La configuración compartida del paquete carga el `xschemrc` oficial desde esa ubicación. Basta trabajar con una copia extraída.

```sh
sha256sum --quiet --strict -c SHA256SUMS.txt
python3 -B Herramientas/ejecutar.py 3
```

Usa 3, 4, 5, 7, 8, 9, 10 u 11. El script crea una corrida fechada y copia las entradas. Para editar, abre `TB_*.sch` desde la carpeta del banco en la extracción. Este ejemplo asigna un directorio nuevo a las operaciones de la sesión gráfica.

```sh
export PDK_ROOT=/usr/local/share/pdk PDK=sky130A
mkdir -p Corridas
salida_xschem=$(mktemp -d "$PWD/Corridas/Edicion_$(date -u +%Y%m%dT%H%M%SZ)_XXXXXX")
cd Bancos/03_NOR2_COMPACT
xschem --rcfile ../../Herramientas/xschemrc -o "$salida_xschem" TB_NOR2_COMPACT.sch
```

Tras editar las propiedades de las fuentes en esa copia del paquete, llama a `Herramientas/ejecutar.py` como en el primer ejemplo para que cada ejecución escriba sus resultados en una corrida nueva. Desde Ngspice se puede cargar un RAW guardado con `load ondas.raw`. Los verificadores complementarios de paridad y de RING5 usan además las rutas históricas del proyecto, declaradas en `Registros/REFERENCIAS.json` y `Registros/RING5_REFERENCIAS.sha256`.
