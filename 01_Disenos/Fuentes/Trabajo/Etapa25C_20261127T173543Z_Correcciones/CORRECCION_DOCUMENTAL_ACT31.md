# Fe de erratas · Actividad 31, CURRENT_SOURCE · H-08

Revisión documental de la sección «Caracterización nominal y comparación a polarización común» del informe de la Etapa 21, revisión de diseño `20261127T025526509781999Z_principal`. El SHA-256 del [informe original](Evidencias/31/INFORME.md) es `209d5b597392e53309ae5ce31a04625b4b39463fb7953f62840570630d7e5d94`. La corrección sustituye el rótulo de la fila de Vth, cuya barra vertical se interpretaba como un delimitador de celda. [Matriz histórica](Evidencias/31/MATRIZ.md) · [Procedencia de las copias](Registros/ORIGEN_EVIDENCIAS.csv)

## Punto de operación y lectura

TT, 27 °C, VDD = 1.800 V, VBIAS = 0.444 V y VOUT fijado a 0.900 V. El banco conecta 10 fF a la salida. `CURRENT_SOURCE` usa un solo PMOS `pfet_01v8` W/L = 8/2 µm, nf=1 y multiplicidad 1, fuente y cuerpo a VDD en la referencia reducida. El pre observa `xdut.xm1` en el netlist esquemático. Post observa `xdut.x0` en `CURRENT_SOURCE_RC_sim.spice`, con D/S y geometrías asociadas orientadas para el banco. Ambas columnas se recuperaron del `op` que precede al barrido DC, de la variable BSIM4 `@m…[vth]`. Ngspice almacenó ambas lecturas positivas en la orientación de magnitudes del PMOS de esos bancos. La tabla conserva |Vth| en voltios. [Banco pre](Evidencias/31/pre/dc_444mV.spice) · [Banco post](Evidencias/31/post/dc_444mV.spice) · [Conectividad](Evidencias/31/fisico/conectividad_rc.json)

El OP guardado contiene **1.0451807280128607 V pre** y **1.0453327482747989 V post**, diferencia post−pre **0.152020261938 mV**. El CSV comparativo redondea a la representación decimal de esos mismos flotantes. La tabla mantiene la precisión de presentación original (cuatro decimales). [OP pre](Evidencias/31/pre/dc_444mV_op.tsv) · [OP post](Evidencias/31/post/dc_444mV_op.tsv) · [Comparación](Evidencias/31/comparacion_pre_post.csv)

## Tabla corregida

| Magnitud | Pre | Post RC |
|---|---:|---:|
| Corriente a VOUT = 0.9 V (µA) | 15.032 | 14.967 |
| Potencia de VDD (µW) | 27.058 | 26.94 |
| Potencia aproximada del DUT (µW) | 13.529 | 13.47 |
| gm BSIM4 (µS) | 87.925 | 87.733 |
| gds BSIM4 (µS) | 0.22328 | 0.22255 |
| Rout por derivada DC (MΩ) | 4.4788 | 4.513 |
| 1/gds (MΩ) | 4.4787 | 4.4934 |
| Rout por inyección AC a 1 Hz (MΩ) | 4.4787 | 4.513 |
| dIOUT/dVBIAS DC (µS) | -87.924 | -87.351 |
| dIOUT/dVBIAS AC (µS) | -87.924 | -87.351 |
| VSG interno (V) | 1.356 | 1.3554 |
| VSD interno (V) | 0.9 | 0.89884 |
| VBS interno, convención Ngspice (mV) | -0.0009395 | -0.58836 |
| Magnitud de Vth BSIM4 (V) | 1.0452 | 1.0453 |
| Vdsat BSIM4 en el nominal (V) | 0.29009 | 0.28951 |
| VOUT máximo en saturación (V) | 1.5099 | 1.5094 |
| Headroom mínimo para saturación (V) | 0.29009 | 0.29065 |
| Variación pico a pico dentro de saturación / I nominal (%) | 5.3269 | 5.3408 |
| ZOUT con 10 fF a 1 MHz (MΩ) | 4.1361 | 4.041 |
| ZOUT con 10 fF a 100 MHz (kΩ) | 107.8 | 90.736 |
| Intervalo de VOUT dentro de ±1 % (V) | 0.0000–1.3095 | 0.0000–1.3099 |
| Intervalo de VOUT dentro de ±5 % (V) | 0.0000–1.5182 | 0.0000–1.5179 |

La comprobación comparó todas las líneas con la tabla original. Las otras 21 filas de magnitudes y ambos valores de Vth se conservaron literalmente. Todas las filas de la tabla corregida tienen tres columnas.
