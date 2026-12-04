# Auditoría de OPAMP_1STAGE

La fila 32, sección IV, página 2 del PDF especifica el diseño de dos etapas. La página 1 requiere esquemático con puertos, simulación eléctrica, layout, DRC, extracción, simulación post-layout, LVS e inspección KLayout. La huella del PDF coincide con el registro de requisitos. El operacional histórico es el punto de partida didáctico.

## Evidencia y procedencia

Se cotejaron 35 archivos de la carpeta histórica frente al TAR de respaldo de 9 de noviembre y frente al ZIP de entrega de 23 de noviembre. Las dos copias concuerdan byte a byte. Se verificaron los manifiestos de entrada de las actividades 27, 28, 29 y 31. Para la actividad 30 se verificaron las 136 entradas del ZIP interno. La copia activa presenta las 16 diferencias ya registradas en logs y gráficas SVG. Se consultaron como referencias de arquitectura y de procedimiento de medición. El operacional usa dimensiones y polarización propias. [Cotejo de archivos históricos](referencias/ARCHIVOS_HISTORICOS.log) · [Verificación de manifiestos](referencias/ACTIVIDADES_27_29_31.log) · [Antecedente original](<../../Xschem/Analogicos_SKY130/OPAMP_1STAGE/EXPLICACION.md>)

La carpeta histórica contiene dos esquemáticos Xschem, sus netlists planos, gráficas, archivos RAW, tablas y registro de simulación. El esquemático de presentación incluye alimentación, carga, referencia y fuentes controladas de entrada. El banco agrega las rutinas de OP, DC, AC y transitorio. Su bloque de control incluye un `cd` a la carpeta histórica. El banco de auditoría se ejecutó en una carpeta nueva tras suprimir ese `cd` y agregar `quit` al control. La búsqueda en la carpeta analógica histórica, layouts, TAR y ZIP no localizó un layout, GDSII ni informes DRC/LVS vinculados a ese circuito.

## Dispositivos y polarización histórica

| MOS | Función | W/L (µm) | D/G/S/B | ID (µA) | gm (µS) | gmb (µS) | gds (µS) | Vth (V) | Vdsat (V) | Margen BSIM (V) |
|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|
| M1 | Entrada en rama diodo | 10/1 | NX/VINP/TAIL/0 | 20.454 | 289.25 | 57.22 | 3.88 | 0.656 | 0.128 | 0.164 |
| M2 | Entrada en rama de salida | 10/1 | VOUT/VINN/TAIL/0 | 20.295 | 291.30 | 57.61 | 1.84 | 0.656 | 0.126 | 0.439 |
| M3 | PMOS de carga en diodo | 20/1 | NX/NX/VDD/VDD | 20.454 | 215.01 | 57.07 | 0.53 | 1.033 | 0.163 | 1.010 |
| M4 | PMOS de carga espejo 1:1 | 20/1 | VOUT/NX/VDD/VDD | 20.295 | 213.39 | 56.73 | 0.65 | 1.033 | 0.163 | 0.737 |
| M5 | Sumidero de cola | 10/2 | TAIL/VBIAS/0/0 | 40.749 | 304.57 | 72.26 | 8.13 | 0.547 | 0.226 | 0.109 |
| M6 | Diodo de referencia NMOS | 5/2 | VBIAS/VBIAS/0/0 | 20.000 | 154.88 | 36.71 | 1.02 | 0.550 | 0.225 | 0.581 |

Todos tienen un dedo y multiplicidad 1. Los cuerpos PMOS se conectan a VDD y los NMOS a GND. A TT, 1.8 V y 27 °C con VCM = 1.1 V e IREF = 20 µA, TAIL = 0.3351 V, NX = 0.6272 V y VBIAS = 0.8051 V. El espejo NMOS convierte la corriente externa en una referencia integrada y el sumidero entrega 40.749 µA. El banco fijó VINP–VINN en +2.8825 mV para obtener 0.9000 V con 1 pF externo. Los seis dispositivos estaban en saturación en ese punto. [Datos BSIM4 históricos](<../../Xschem/Analogicos_SKY130/OPAMP_1STAGE/transistores.csv>)

## Ganancia histórica y alcance reutilizable

La salida original crece con VINP–VINN. Al elevar VINP aumenta la corriente por el diodo PMOS, la carga espejo inyecta más corriente a la salida y el NMOS de esa rama conduce menos. Se midieron 116.162 V/V, 41.301 dB, banda abierta de 385.633 kHz, cruce de magnitud de 43.769 MHz y ganancia transitoria de 116.159 V/V. La prueba transitoria excitó 50 µV pico a 1 kHz. El barrido diferencial cubría ±10 mV y mostraba la transición entre rieles con la región lineal alrededor del ajuste. La evidencia histórica establece saturación solo en el reposo indicado y las curvas no delimitan ICMR ni excursión saturada. El cruce AC histórico tampoco mide retorno de lazo.

Se conserva el par NMOS, la carga espejo PMOS y la conversión IREF a una tensión de polarización mediante un NMOS diodo. La corriente, las dimensiones, el punto de reposo y el etiquetado de las entradas se rediseñaron. Un PMOS de fuente común es inversor y aprovecha el nivel de N1 cercano a 0.64 V, donde (V_{SG}) resulta suficiente. El nodo de salida de la primera etapa histórica se convierte en N1. La entrada del NMOS bajo la rama diodo pasa a ser VINN y la entrada de la rama N1 pasa a ser VINP. El resultado conserva realimentación negativa cuando se une VOUT a VINN.

La actividad 27 aportó el precedente para medir la región analógica y el RC de Magic. La 28 aportó el método de caracterización de una etapa de fuente común y su margen de polarización. La 29 aportó mediciones de seguidor y comparación de impedancias. La 30 aportó el precedente de una referencia de corriente externa aplicada a un espejo integrado. La 31 mostró una sensibilidad de 87.31 µA/V del PMOS con VBIAS absoluta fija a 1.7–1.9 V. En la revisión nueva la corriente externa programa una referencia NMOS y el PMOS de salida queda controlado por N1. [Informe de la actividad 31](../Etapa21_20261127T024128Z_Act31_CURRENT_SOURCE/INFORME.md)

El nuevo replay del banco histórico obtuvo 41.3013 dB a 1 kHz, 116.1592 V/V de ganancia transitoria y 0.101469 % de THD mediante Fourier de una sola vuelta. Estos valores concuerdan con el registro histórico dentro de la precisión reportada.

Netlist de auditoría (referencia histórica) · Log de auditoría (referencia histórica)
