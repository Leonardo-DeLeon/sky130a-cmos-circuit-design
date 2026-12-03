# Entorno de referencia

| Componente | Referencia verificada | Uso |
|---|---|---|
| Python base | 3.8.10 | Visor y herramientas estándar. |
| CPython | 3.12.12 | NumPy 2.5.5 y Matplotlib 3.11.2. Dependencias fijadas en `requirements-graficas.txt`. |
| CPython | 3.13.18 | KLayout API 0.30.14. |
| Xschem | 3.4.8RC | Esquemáticos, bancos y generación de netlists. |
| Ngspice | 47 | Simulación pre y post, RAW y visualización. |
| Magic | 8.3.681 | Layout, reglas, extracción y GDSII. |
| Netgen | 1.5.323 | LVS con `sky130A_setup.tcl`. |
| KLayout Windows | 0.30.12 | Apertura visual GDSII en modo visor. |
| open_pdks SKY130A | 1.0.607 · commit `1fa8856ba7699464219b3c76b5345153ae191149` | Modelos, reglas, setup y capas. |
| Plataforma validada | Ubuntu en WSL2 x86_64 · glibc 2.31 | GUI por WSLg e interoperabilidad Windows. |

El ZIP académico requiere una instalación externa de las herramientas y el PDK, y dependencias Python para los análisis correspondientes. Bash y coreutils intervienen en la ejecución y verificación. Las referencias de procedencia en informes, registros y recetas archivadas documentan las corridas de origen. Los lanzamientos activos toman la raíz del paquete y el PDK configurado.
[Instalación](GUIA_INSTALACION_SKY130A.md)
