# RING5 · tensiones simultáneas en los terminales MOS

**H-09 cerrado por cobertura de evidencia. H-25A-01 abierto por excursiones de polaridad en nominal.** A TT, 27 °C y 10 fF, los casos nominales de 1.8 V cruzan el extremo de 0 V de los rangos publicados de VGS y VDS. Sus magnitudes máximas quedan bajo 1.95 V. A 1.85 V el pre-layout también rebasa el extremo de ±1.95 V en su polaridad de operación. En el post-layout RC a 1.85 V aparece el cruce de polaridad y las magnitudes quedan bajo 1.95 V. Las cuatro corridas mantienen oscilación. El diseño histórico conserva su revisión `20261127T035756447924365Z_principal` y cualquier intervención queda pendiente de autorización.

## Identidad, estímulo y mediciones

- A es pre-layout a 1.8 V, B es post-layout RC a 1.8 V, C es pre-layout a 1.85 V y D es post-layout RC a 1.85 V. «C_pos» es el nombre histórico de ambos bancos nominales.
- Se conservó el pulso de arranque de 1 µA hacia N5. Comienza a 0.100 ns, sube en 5 ps, se mantiene hasta 0.135 ns y llega a cero a 0.140 ns. Se conservaron la duración de 55 ns, `reltol=1e-5`, `abstol=1e-13` y `vntol=1e-7`. Los únicos cambios al banco de comparación son la inclusión desde la copia con hash igual y la selección de vectores. Las variantes numéricas también cambian método y paso máximo.
- Se cotejaron los 16 MOS de 0.42/0.15 µm. Se contrajo solo la red R para determinar conectividad, y se comprobó cada MOS físico por modelo, compuerta, cuerpo, difusión y posición X en `.res.ext`. Los tres inversores paralelos se asignaron a BUF1–BUF3 por sus desplazamientos en el Magic jerárquico. El orden D/S de los 16 dispositivos RC coincide con la conexión de referencia y se conserva el signo de D/G/S/B tal como se netlisteó.
- Cada RAW guardó simultáneamente los nodos terminales únicos, más las señales de referencia. En pre los nodos comunes comparten vector y la masa del simulador equivale a 0 V. En RC se guardaron los 64 nodos locales D/G/S/B, separados por el resistivo, además de los nodos lógicos. Restas usadas: G–S, G–D, D–S, B–S y B–D.
- Se usa el tiempo adaptativo de Ngspice. El CSV informa mínimo, máximo, máximo absoluto, sus tiempos, pares de nodos, número de puntos y duración por lado. Los cruces de límite se interpolan linealmente entre muestras y se suman por MOS y magnitud. Arranque abarca desde t=0 hasta el asentamiento del banco de referencia para cada caso. La ventana 33–55 ns reproduce el último 40 % usado para la frecuencia estacionaria. Se conserva también la ventana intermedia y el intervalo completo. Los tiempos exactos de pico corresponden al extremo muestreado y pueden caer en diferentes ciclos equivalentes al cambiar el integrador.

[Mapa de los 16 MOS](<../../../../01_Disenos/Fuentes/Trabajo/Etapa25A_20261127T055308Z_Evidencias/RING5/mapa_terminales.csv>) · Esquema netlisteado (referencia histórica) · RC exacto (referencia histórica) · [Coordenadas de extracción](<../../../../01_Disenos/Fuentes/Trabajo/Etapa25A_20261127T055308Z_Evidencias/RING5/historico/fisico/RING5_FLAT.res.ext>) · LVS guardado (referencia histórica)

## Rangos publicados

| Modelo | VGS (V) | VDS (V) | VBS (V) |
|---|---|---|---|
| nfet_01v8 | 0 a +1.95 | 0 a +1.95 | −1.95 a +0.30 |
| pfet_01v8 | −1.95 a 0 | −1.95 a 0 | −0.10 a +1.95 |

Se contabilizan ambos extremos de cada intervalo publicado con los terminales explícitos del netlist. El CSV separa la salida por el extremo de 0 V de VGS/VDS del exceso en la polaridad de operación de 1.95 V. VGD y VBD quedan como diagnósticos, con columnas de límite y duración vacías. Estos intervalos describen la validez publicada de los modelos SPICE. La evaluación de fiabilidad física requeriría especificaciones y evidencia de calificación por separado. [SkyWater SKY130 PDK Device Details](https://skywater-pdk.readthedocs.io/en/main/rules/device-details.html) · Límites tabulados (referencia histórica)

## Resultados a 0.5 ps, trapezoidal

| Caso | Máx. abs. VGS (V) | Máx. abs. VDS (V) | Máx. abs. VBS (V) | MOS fuera del rango estricto VGS / VDS / VBS | Pares MOS-magnitud en exceso de 1.95 V | Mayor duración fuera (ns) |
|---|---:|---:|---:|---:|---:|---:|
| A | 1.936780 (x5.xm1) | 1.936780 (x4.xm1) | 0.000000 (x1.xm1) | 12 / 12 / 0 | 0 | 8.960696 (x1.xm2 VDS) |
| B | 1.888187 (x11) | 1.885349 (x7) | 0.050401 (x9) | 12 / 15 / 0 | 0 | 8.771713 (x14 VGS) |
| C | 1.987144 (x5.xm1) | 1.987144 (x4.xm1) | 0.000000 (x1.xm1) | 12 / 12 / 0 | 10 | 10.102587 (x2.xm1 VDS) |
| D | 1.938291 (x11) | 1.935361 (x7) | 0.053936 (x9) | 12 / 15 / 0 | 0 | 8.576893 (x14 VGS) |

En el pre de estrés se detectaron cinco MOS con exceso en VGS y cinco en VDS al recorrer los 55 ns. El peor extremo NMOS fue +1.987144 V a 12.293750 ns, VGS de x5.xm1 y VDS de x4.xm1. Cada par acumuló 1.868111 ns sobre 1.95 V. El extremo PMOS fue −1.964529 V. Los excesos de 1.95 V se observaron después del arranque, incluso entre 33 y 55 ns. VBS se mantuvo dentro de su intervalo publicado en los cuatro casos. [Extremos, fases y duraciones](RING5_TENSIONES_TERMINALES.csv) · Intervalos por cruce (referencia histórica)

### Extremos de polaridad inversa en nominal

| Caso | Magnitud | Modelo | MOS de referencia | Instancia medida | Extremo (V) | Tiempo (ns) | Duración fuera (ns en 55 ns) |
|---|---|---|---|---|---:|---:|---:|
| A | VGS | nfet | x4.xm1 | x4.xm1 | -0.117210 | 46.958250 | 5.278926 |
| A | VGS | pfet | x5.xm2 | x5.xm2 | 0.136780 | 19.382750 | 4.670275 |
| A | VDS | nfet | x3.xm1 | x3.xm1 | -0.117210 | 46.958250 | 5.278926 |
| A | VDS | pfet | x4.xm2 | x4.xm2 | 0.136780 | 19.382750 | 4.670275 |
| B | VGS | nfet | x4.xm1 | x11 | -0.070221 | 27.284750 | 4.972508 |
| B | VGS | pfet | x4.xm2 | x4 | 0.089122 | 21.557750 | 5.603221 |
| B | VDS | nfet | x3.xm1 | x7 | -0.070074 | 20.518750 | 4.990478 |
| B | VDS | pfet | x3.xm2 | x2 | 0.084055 | 40.503250 | 5.593695 |

Las excursiones nominales se repiten en régimen estacionario y también se detectaron cruces de polaridad en el arranque. Se registra H-25A-01 como observación nueva de aplicabilidad del modelo a terminales en conmutación. La actividad 33 acredita el objetivo académico de oscilación y retardos, con observaciones en los pasos 2 y 6. Se conservan VDD nominal de 1.8 V y las evidencias de la revisión publicada.

## Convergencia y efecto de las sondas

La frecuencia es el inverso del periodo medio entre cruces ascendentes de N5 a VDD/2 desde 33 ns. El banco instrumentado conservó la frecuencia histórica con trap 2 ps para los cuatro casos, con diferencia relativa inferior a 10⁻⁹ %. Sobre las 20 corridas, la diferencia máxima con la referencia fue 0.03019 %, dentro del 1 % del criterio original.

| Caso | Arranque hasta (ns) | Referencia histórica (MHz) | Trap 2 ps (MHz) | Trap 0.5 ps (MHz) | Gear 0.5 ps (MHz) |
|---|---:|---:|---:|---:|---:|
| A | 0.310251 | 3078.925680 | 3078.925680 | 3079.752747 | 3079.594786 |
| B | 1.130350 | 1477.865144 | 1477.865144 | 1477.955593 | 1477.938350 |
| C | 0.291993 | 3226.503316 | 3226.503316 | 3227.477321 | 3227.291090 |
| D | 1.066444 | 1549.776479 | 1549.776479 | 1549.883323 | 1549.862915 |

| Comparación | Δ máximo de extremos en arranque (mV) | Δ máximo de extremos en 0–55 ns (mV) | Δ máximo de extremos estacionarios (mV) | Δ máximo de duración estricta por par (ns) | Δ máximo de duración de exceso a 1.95 V por par (ns) |
|---|---:|---:|---:|---:|---:|
| trap_2ps ↔ trap_1ps | 7.360 | 1.880 | 0.939 | 0.093145 | 0.062829 |
| trap_1ps ↔ trap_0.5ps | 1.968 | 0.722 | 0.239 | 0.094486 | 0.014354 |
| gear_1ps ↔ gear_0.5ps | 6.908 | 1.109 | 0.739 | 0.196299 | 0.027350 |
| trap_0.5ps ↔ gear_0.5ps | 1.818 | 0.260 | 0.213 | 0.006731 | 0.005483 |

La clasificación de exceso a 1.95 V por dispositivo y magnitud se mantuvo al refinar y al cambiar de método. En la comparación final trap/Gear la diferencia de extremos quedó por debajo de 2 mV durante arranque y de 0.3 mV en la ventana completa y en estacionario. La diferencia más grande de duración total estricta al comparar ambos métodos a 0.5 ps fue 6.731 ps por par. La matriz de convergencia conserva también las comparaciones a paso grueso. Los efectos de selección de vectores se cotejaron conservando las condiciones y el método trap 2 ps de referencia.

Frecuencia (referencia histórica) · Convergencia terminal por fase y MOS (referencia histórica) · [Huellas de los 20 RAW locales](<../../../../01_Disenos/Fuentes/Trabajo/Etapa25A_20261127T055308Z_Evidencias/RING5/SHA256_RAW.csv>) · Índice de las ondas exportadas (referencia histórica)
