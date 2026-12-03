# Independencia del entorno SKY130A

La configuración instala dos venv nuevos en modo offline. CPython 3.12.12 ejecuta NumPy 2.5.5 y Matplotlib 3.11.2 y sus dependencias fijadas. CPython 3.13.18 ejecuta la rueda KLayout 0.30.14. Los tags verificados de las ruedas locales son CPython 3.12 para NumPy y Matplotlib y CPython 3.13 para KLayout. El Python de Ubuntu 3.8.10 soporta el visor, DEC38 y utilidades de biblioteca estándar. Las dependencias nativas de las ruedas disponibles requieren glibc compatible. El host de prueba usó glibc 2.31 y Linux x86_64. [Versiones](Registros/VERSIONES_ENTORNO_PERSISTENTE.log)

Las ruedas de gráficas se reconstruyeron de entradas locales ya descargadas, verificando hashes y tamaños de sus RECORD. Se usaron una copia del intérprete 3.12 y el archivo de distribución de 3.13, y la rueda local de KLayout. Los entornos se instalaron desde cero, sin red. Las referencias a proyecto externo omitido y proyecto externo omitido en el registro describen el origen de esos insumos. Los módulos y los binarios Python utilizados durante las pruebas residen en el área SKY130A. [Instalación](Registros/CONFIGURAR_ENTORNO_PERSISTENTE.log) · Ruedas (referencia histórica) · [SHA-256](Registros/SHA256_RUEDAS_LOCALES.txt)

| Actividad | Prueba desde la ubicación de traslado |
|---|---|
| 29 | Xschem, simulación pre y post RC, DRC, extracción, LVS, GDSII, DRC y LVS de reimportación. Análisis, gráficas e inspección KLayout concluidos. |
| 31 | Se recalcularon los CSV comparativos a partir de copias de los datos guardados. Coincidencia exacta, gráficas nuevas y GDSII leído. |
| 32 | Se recalculó el CSV comparativo con coincidencia exacta. Pasaron gráficas y lectura del GDSII. |
| 33 | Se recalculó el CSV comparativo con coincidencia exacta. Pasaron las gráficas de datos guardados y la lectura del GDSII. |

En la actividad 29 coinciden las 79 métricas pre por valor. En post, la máxima diferencia relativa observada fue 0.00201 % en VBS de M2, equivalente a 8.54 nV. El cotejo conserva cada delta numérico. [Comparación con la revisión](Evidencias/Act29/COTEJO_REVISION.csv)

Los scripts usan las variables de selección de intérprete y herramienta. Los modelos se comprueban contra el PDK configurado, con un manifiesto operativo de rutas relativas. Las pruebas de 31–33 se limitan al análisis e inspección representativos. La GUI Windows se configura explícitamente y requiere interop. [Inventario](INVENTARIO_DEPENDENCIAS.csv) · [Cambios](Registros/ADAPTACIONES_SCRIPTS.csv) · [Evidencias](INDICE_EVIDENCIAS.md)
