# Registro de validación de la preparación

Fecha local 3 de diciembre de 2026. Fuente única de diseño `PROYECTO_SKY130A_ENTREGA_FINAL_R2.zip`. La huella del ZIP coincide con `6d233ac8ee9aa4494d5a2f12558b5046ab566b4634bf282b58c6786cd9649982`. SHA-256 del archivo de checksum `4a3cc543e0f3c7c0076750a7a628ffebfead92745a91a012268eb2d8418e2331`. Se cotejó el respaldo byte por byte y con `sha256sum -c`.

| Verificación actual | Resultado |
|---|---|
| ZIP R2 y sello global académico | 4579 archivos extraídos con CRC y 4578 entradas del sello cotejadas. |
| Actividades, fichas y catálogo | 27/27 completas en el registro académico, con las fichas relativas y las variantes de R2. |
| Bancos y paneles | 38/38 bancos idénticos a R2 y 88 paneles concordantes entre los esquemáticos y el JSON. |
| Símbolos | 177 copias corregidas identificadas por el hash del mapa anterior y el sello R2. Los 258 archivos `.sym` son idénticos en la copia. |
| Netlisting Xschem | 38/38 esquemáticos de banco netlistados en carpetas temporales con el perfil portátil. |
| Bancos SPICE | 203/203 referencias pre y post resueltas mediante la validación estática de entradas del visor. |
| Rutas Markdown | 6416 enlaces locales comprobados en el corte de validación estructural, incluidos 51 del README. Las referencias históricas a elementos ausentes de R2 quedaron como texto. |
| Permisos y sintaxis | 121 ejecutables. Comprobados 104 scripts Bash y 223 archivos Python. Los cinco scripts registrados en el menú de reproducción tienen permiso de ejecución. Se habilitó ese permiso en el script DEC38. |
| Integridad de la copia | Manifiesto SHA-256 de publicación comprobado. Los cuatro sellos operativos de entradas y sus cuatro manifiestos del PDK externo se verificaron. |
| Evidencia física y simulación | Se cotejaron contra R2 sus layouts, GDSII y datos. DRC, LVS, KLayout y métricas se documentan como evidencia histórica de las revisiones ensayadas. |
| Git y GitHub CLI | Git 2.25.1. `gh` ausente de PATH y ubicaciones habituales inspeccionadas. Autenticación y cuenta pendientes de una conexión estable. |

Las comprobaciones usaron `PDK_ROOT=/usr/local/share/pdk`, `PDK=sky130A`, las herramientas EDA locales y Python 3.8.10. La inspección en Etapa 29A/B fue estática, con netlisting Xschem como prueba de dependencias. La actualización interactiva de ondas y la inspección gráfica del GDSII se documentan en las evidencias históricas de R2. KLayout GUI aparece como opcional sin configurar en la corrida actual. [Registros del visor](COMPROBACION_R2.log) · [Comprobación estructural](COMPROBACION_ESTRUCTURAL.log) · [Bancos y paneles](BANCOS_PANELES.csv) · [Símbolos](SIMBOLOS_R2.csv) · [Netlisting](NETLIST_XSCHEM.csv)

La matriz académica registra 243 criterios, con 209 que cumplen y 34 que cumplen con observaciones. El detalle de los modelos ensayados permanece en el proyecto. [Matriz final](../04_Documentacion/MATRIZ_CUMPLIMIENTO_FINAL.csv) · [Limitaciones](../04_Documentacion/LIMITACIONES_TECNICAS.md)
