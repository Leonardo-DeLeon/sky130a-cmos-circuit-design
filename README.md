# SKY130A CMOS Circuit Design

Colección académica de **27 circuitos integrados CMOS** diseñados a nivel transistor con el PDK abierto **SkyWater SKY130A de 130 nm**. La entrega R2 reúne compuertas lógicas, bloques combinacionales y secuenciales, y circuitos analógicos. Incluye diseños, bancos de prueba y evidencias para seguir cada revisión desde el esquemático hasta la inspección del GDSII.

El objetivo es practicar diseño jerárquico, dimensionamiento y polarización, verificar el comportamiento eléctrico e identificar cómo cambian las medidas al incorporar parásitos del layout. Las 27 actividades constan como completas en el cierre académico. R2 integra 177 copias corregidas de 41 símbolos y 38 bancos Xschem con 88 paneles de gráficas. [Estado y revisiones](04_Documentacion/ESTADO_PROYECTO.md) · [Matriz de cumplimiento](04_Documentacion/MATRIZ_CUMPLIMIENTO_FINAL.csv)

## Flujo de diseño y verificación

1. Captura esquemática y testbench en **Xschem**.
2. Simulación pre-layout en **Ngspice** con análisis DC, AC o transitorio según la actividad.
3. Layout y verificación **DRC** en **Magic** con las reglas SKY130A.
4. Extracción de dispositivos para LVS y de parásitos para simulación. **C** indica extracción capacitiva y **RC** incluye resistencia distribuida.
5. Simulación post-layout y comparación con pre-layout bajo las condiciones documentadas.
6. Verificación **LVS** con **Netgen** e inspección de la jerarquía y las capas del **GDSII** con **KLayout**.

Las fichas enlazan las revisiones, datos guardados y variantes didácticas. La [matriz de reproducibilidad](04_Documentacion/MATRIZ_REPRODUCIBILIDAD.csv) documenta el alcance de cada corrida trasladada y el origen de las verificaciones físicas.

## Actividades oficiales

Compuertas lógicas (01–07), combinacionales (08–16), secuenciales (17–20) y analógicas (27–33). La numeración sigue el [programa académico](04_Documentacion/REQUISITOS_PDF.md).

| N.º | Actividad | Modelo post-layout | Estado académico |
|---:|---|:---:|---|
| 01 | [INV corregido](01_Disenos/01.md) | C | Completa |
| 02 | [NAND2](01_Disenos/02.md) | C | Completa |
| 03 | [NOR2 compacta](01_Disenos/03.md) | C | Completa |
| 04 | [AND2 compacta 2026-10-19](01_Disenos/04.md) | C | Completa |
| 05 | [OR2](01_Disenos/05.md) | C | Completa |
| 06 | [XOR2 CMOS](01_Disenos/06.md) | C | Completa |
| 07 | [XNOR2](01_Disenos/07.md) | C | Completa |
| 08 | [NAND4](01_Disenos/08.md) | C | Completa |
| 09 | [NOR4](01_Disenos/09.md) | C | Completa |
| 10 | [MUX4:1 jerárquico](01_Disenos/10.md) | RC | Completa |
| 11 | [Decodificador 3 a 8](01_Disenos/11.md) | RC | Completa |
| 12 | [Medio sumador](01_Disenos/12.md) | RC | Completa |
| 13 | [Sumador completo](01_Disenos/13.md) | RC | Completa |
| 14 | [RCA4](01_Disenos/14.md) | RC | Completa |
| 15 | [CMP2](01_Disenos/15.md) | RC | Completa |
| 16 | [CMP4](01_Disenos/16.md) | RC | Completa |
| 17 | [Latch SR CMOS](01_Disenos/17.md) | RC | Completa |
| 18 | [Flip-Flop D maestro-esclavo](01_Disenos/18.md) | RC | Completa |
| 19 | [Flip-Flop JK](01_Disenos/19.md) | RC | Completa |
| 20 | [CONTADOR4](01_Disenos/20.md) | RC | Completa |
| 27 | [INV como amplificador](01_Disenos/27.md) | RC | Completa |
| 28 | [CS_TRIODE_LOAD · NMOS y carga PMOS integrada](01_Disenos/28.md) | RC | Completa |
| 29 | [Seguidor NMOS con sumidero NMOS](01_Disenos/29.md) | RC | Completa |
| 30 | [Espejo NMOS 1:1](01_Disenos/30.md) | C | Completa |
| 31 | [Fuente PMOS programada por VBIAS](01_Disenos/31.md) | RC | Completa |
| 32 | [Operacional CMOS de dos etapas · revisión definitiva](01_Disenos/32.md) | RC | Completa |
| 33 | [RING5 · cinco etapas y buffer integrado](01_Disenos/33.md) | RC | Completa |

## Resultados digitales

El **contador síncrono de 4 bits** completó las 46 capturas nominales en los modelos pre-layout y post-layout RC, incluidas dos vueltas completas. El ensayo usó TT, 1,8 V, 27 °C, carga de 10 fF y un periodo de 26 ns. El layout registró cero violaciones DRC y coincidencia LVS única. [Informe de la actividad 20](01_Disenos/Fuentes/Trabajo/Etapa17_20261126T212356Z_Act20_CONTADOR4/INFORME.md)

| Esquemático exportado de Xschem | Layout inspeccionado en KLayout |
|---|---|
| ![Esquemático del contador de cuatro bits](01_Disenos/Fuentes/Trabajo/Etapa17_20261126T212356Z_Act20_CONTADOR4/20261126T212356Z_principal/vistas_xschem/CONTADOR4.svg) | ![Layout SKY130A del contador de cuatro bits](01_Disenos/Fuentes/Trabajo/Etapa17_20261126T212356Z_Act20_CONTADOR4/20261126T212356Z_principal/fisico/CONTADOR4_klayout.png) |

![Desbordamiento del contador en simulación pre-layout y post-layout RC](01_Disenos/Fuentes/Trabajo/Etapa17_20261126T212356Z_Act20_CONTADOR4/20261126T212356Z_principal/desbordamiento_pre_post.svg)

## Resultados analógicos

El **operacional CMOS de dos etapas** obtuvo 79,879 dB de ganancia diferencial, 10,964 MHz de cruce de lazo y 69,092° de margen de fase post-layout RC a TT, 1,8 V, 27 °C y 100 fF externos. [Informe de la actividad 32](01_Disenos/Fuentes/Trabajo/Etapa22_20261127T030801Z_Act32_OPAMP_2STAGE/INFORME.md) · [Datos pre/post](01_Disenos/Fuentes/Trabajo/Etapa22_20261127T030801Z_Act32_OPAMP_2STAGE/20261127T032118198076986Z_principal/comparacion.csv)

| Esquemático exportado de Xschem | Layout inspeccionado en KLayout |
|---|---|
| ![Esquemático del operacional CMOS de dos etapas](01_Disenos/Fuentes/Trabajo/Etapa22_20261127T030801Z_Act32_OPAMP_2STAGE/20261127T032118198076986Z_principal/OPAMP_2STAGE.svg) | ![Layout SKY130A del operacional de dos etapas](01_Disenos/Fuentes/Trabajo/Etapa22_20261127T030801Z_Act32_OPAMP_2STAGE/20261127T032118198076986Z_principal/fisico/OPAMP_2STAGE_klayout.png) |

![Diagrama de Bode del retorno de lazo pre-layout y post-layout RC](01_Disenos/Fuentes/Trabajo/Etapa22_20261127T030801Z_Act32_OPAMP_2STAGE/20261127T032118198076986Z_principal/bode_lazo.svg)

Captura histórica de Xschem del espejo NMOS 1:1, conservada como evidencia de la [actividad 30](01_Disenos/30.md).

![Captura del esquemático del espejo de corriente NMOS](01_Disenos/Fuentes/Trabajo/Etapa25A_20261127T055308Z_Evidencias/Espejo/Espejo_Corriente_NMOS_1a1_historico/resultados/espejo_corriente.png)

## Instalación y visor

Trabaja en Linux o WSL2 desde el sistema de archivos de Linux. Instala Python 3.8 o posterior, Xschem, Ngspice, Magic, Netgen y el PDK SKY130A por separado. Para abrir vistas gráficas necesitas una sesión gráfica compatible. KLayout se puede usar como aplicación nativa o configurar mediante `KLAYOUT_EXE`. La [guía de instalación](04_Documentacion/GUIA_INSTALACION_SKY130A.md) detalla versiones y dependencias opcionales de análisis.

~~~bash
export PDK_ROOT=/usr/local/share/pdk
export PDK=sky130A
sha256sum --strict --quiet -c 05_Manifiestos/SHA256SUMS_PUBLICACION.txt
./circuitos --comprobar
./circuitos --inventario
./circuitos
~~~

En el visor elige una familia y una actividad. La revisión definitiva ofrece esquemático, bancos, análisis guardados, layout, GDSII, extracciones, DRC y LVS. El menú de variantes permite consultar otras implementaciones. [Guía de uso](04_Documentacion/GUIA_USO_PORTABLE.md) · [Demostración de las 27 actividades](04_Documentacion/GUIA_DEMOSTRACION_27_ACTIVIDADES.md)

### Testbenches interactivos

En la actividad elige **2**, selecciona el banco y escribe `REPRODUCIR`. En Xschem pulsa **Netlist** y **Simulate**. Los paneles están debajo del esquemático. Usa **Ctrl+clic** sobre la flecha de **LOAD WAVES** para recargar las ondas si hace falta. El visor guarda las corridas en `02_Simulaciones/Corridas/` o en el destino configurado con `SKY130_RUNS`. R2 verificó la actualización con Xschem 3.4.8RC y Ngspice 47. [Detalles de ejecución](04_Documentacion/GUIA_USO_PORTABLE.md#simulación-interactiva-en-xschem)

## Versión navegable y descarga académica

El repositorio conserva las fichas, los diseños y las evidencias técnicas, incluidos los RAW y las tablas de simulación de gran tamaño. Su manifiesto corresponde a esta copia. La entrega académica completa conserva las huellas originales y se extrae en su propia carpeta `SKY130A_PORTABLE`.

La futura Release `v1.0.0` tiene previstos `PROYECTO_SKY130A_ENTREGA_FINAL_R2.zip` y `PROYECTO_SKY130A_ENTREGA_FINAL_R2.zip.sha256`, sujetos a la revisión de distribución del paquete. Cuando estén disponibles en **Releases**, descarga ambos en la misma carpeta y ejecuta `sha256sum -c PROYECTO_SKY130A_ENTREGA_FINAL_R2.zip.sha256` antes de extraer. [Notas de Release](09_Publicacion/NOTAS_RELEASE.md) · [Plan de publicación](09_Publicacion/PLAN_PUBLICACION.md)

## Alcance técnico y derechos

Los resultados son de validación académica para las condiciones, versiones, cargas y esquinas ensayadas. La calificación para fabricación queda fuera de ese alcance. El oscilador RING5 conserva el hallazgo abierto H-25A-01 sobre excursiones de VGS y VDS. Las fichas de lógica y temporización documentan, entre otros efectos, los hazards durante transiciones simultáneas. [Limitaciones técnicas](04_Documentacion/LIMITACIONES_TECNICAS.md)

La licencia del trabajo original está pendiente de aprobación. Los componentes de terceros conservan sus avisos. [Avisos de terceros](09_Publicacion/TERCEROS.md) · [Propuesta de licencia](09_Publicacion/PROPUESTA_LICENCIA.md)
