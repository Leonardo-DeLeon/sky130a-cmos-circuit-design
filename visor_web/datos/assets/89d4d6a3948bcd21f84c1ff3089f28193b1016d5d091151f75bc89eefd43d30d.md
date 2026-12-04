## OPAMP_1STAGE

M1 y M2 son el par diferencial NMOS, ambos W/L=10/1 um. M1 recibe VIN+ y drena al nodo NX; M2 recibe VIN- y drena a VOUT. M3 y M4 son PMOS W/L=20/1 um y forman el espejo de carga activa: M3 esta conectado como diodo y fija la puerta de M4. Cuando VIN+ sube respecto a VIN-, M1 demanda mas corriente y el espejo entrega mas corriente a la salida, mientras M2 demanda menos; VOUT aumenta. La salida es positiva respecto a VIN+-VIN-.

M6, NMOS W/L=5/2 um conectado como diodo, convierte IREF=20 uA en VBIAS. M5, W/L=10/2 um, refleja nominalmente el doble y actua como fuente de cola. Su corriente real se acerca a 40.75 uA porque VDS, resistencias y efectos de canal son distintos de los de M6. L=2 um busca reducir la dependencia de la fuente de corriente con el voltaje. El circuito no incluye referencia de corriente autonoma: IREF es una fuente ideal externa que polariza un espejo MOS real.

VCM=1.1 V deja margen para que M5 y el par diferencial permanezcan en saturacion. El banco aplica VINP=VCM+VDIFF/2 y VINN=VCM-VDIFF/2 mediante dos fuentes controladas; estas solo generan las entradas y no sustituyen al amplificador. La excitacion AC diferencial total es 1 V en el analisis linealizado, y la senoidal transitoria es de 50 uV pico diferencial.

Se ajusto VDIFF DC=2.882499695 mV para centrar VOUT cerca de 0.9 V. Esto compensa el desequilibrio sistematico de este punto de operacion, con VDS distintos en las ramas. No representa una medicion de offset aleatorio ni una especificacion de mismatch; no se ejecuto Monte Carlo. El ajuste es propio de TT a 27 C y no garantiza centrado en otras condiciones.

La aproximacion de ganancia es Ad≈gm1/(gds2+gds4); el analisis AC incluye la respuesta del espejo y la fuente de cola. Limitaciones: no es rail-to-rail, no tiene buffer de salida, su ganancia es finita y necesita polarizacion y, para uso practico como operacional, realimentacion apropiada. Estas pruebas son en lazo abierto y no demuestran estabilidad en lazo cerrado, CMRR, PSRR, ruido ni slew rate. El cruce de 0 dB reportado no equivale a una verificacion de margen de fase.

### Resultados y calculos

VOUT=0.900003 V; consumo total=60.749 uA; potencia de VDD=109.348 uW. Ganancia AC=116.16205 V/V; aproximacion con gm/gds=116.14142 V/V. Ganancia transitoria por cociente pico-pico=116.15921; fase a 1 kHz=-0.1488 grados. THD=0.10147%. BW=385632.8 Hz; cruce de magnitud 0 dB=43769147.0 Hz.

| MOS | ID (uA) | gm (uS) | gds (uS) | VGS ext (V) | VDS ext (V) | abs(VTH) (V) | abs(VDSAT) (V) | Region |

|---|---:|---:|---:|---:|---:|---:|---:|---|

| M1 | 20.4538 | 289.2524 | 3.8822 | 0.766310 | 0.292101 | 0.655528 | 0.127913 | saturacion |

| M2 | 20.2951 | 291.3030 | 1.8425 | 0.763427 | 0.564872 | 0.655528 | 0.125872 | saturacion |

| M3 | 20.4538 | 215.0093 | 0.5264 | -1.172767 | -1.172767 | 1.033139 | 0.163164 | saturacion |

| M4 | 20.2951 | 213.3870 | 0.6481 | -1.172767 | -0.899997 | 1.033168 | 0.163143 | saturacion |

| M5 | 40.7489 | 304.5702 | 8.1301 | 0.805143 | 0.335132 | 0.546513 | 0.225983 | saturacion |

| M6 | 20.0000 | 154.8764 | 1.0159 | 0.805143 | 0.805143 | 0.549518 | 0.224529 | saturacion |

### Verificacion numerica de las desigualdades

M1: sobrevoltaje=|VGS|-|VTH|=0.110782 V > 0; |VDS|=0.292101 V >= 0.110782 V. Comprobacion BSIM: |VDS| >= |VDSAT|=0.127913 V.

M2: sobrevoltaje=|VGS|-|VTH|=0.107899 V > 0; |VDS|=0.564872 V >= 0.107899 V. Comprobacion BSIM: |VDS| >= |VDSAT|=0.125872 V.

M3: sobrevoltaje=|VGS|-|VTH|=0.139628 V > 0; |VDS|=1.172767 V >= 0.139628 V. Comprobacion BSIM: |VDS| >= |VDSAT|=0.163164 V.

M4: sobrevoltaje=|VGS|-|VTH|=0.139599 V > 0; |VDS|=0.899997 V >= 0.139599 V. Comprobacion BSIM: |VDS| >= |VDSAT|=0.163143 V.

M5: sobrevoltaje=|VGS|-|VTH|=0.258631 V > 0; |VDS|=0.335132 V >= 0.258631 V. Comprobacion BSIM: |VDS| >= |VDSAT|=0.225983 V.

M6: sobrevoltaje=|VGS|-|VTH|=0.255625 V > 0; |VDS|=0.805143 V >= 0.255625 V. Comprobacion BSIM: |VDS| >= |VDSAT|=0.224529 V.

### Nodos externos del punto de operacion

| Nodo | Voltaje (V) |

|---|---:|

| nx | 0.62723285 |

| tail | 0.33513157 |

| vbias | 0.80514330 |

| vcm | 1.10000000 |

| vdd | 1.80000000 |

| vdiff | 0.00288250 |

| vinn | 1.09855875 |

| vinp | 1.10144125 |

| vout | 0.90000346 |

### Lectura de las graficas

DC: VOUT frente al voltaje de entrada; la pendiente local es la ganancia a baja frecuencia. Lejos del punto de trabajo se observa la perdida de linealidad. Transitorio: los paneles comparten el eje temporal y tienen escalas verticales independientes; compara los maximos y minimos para reconocer inversion o respuesta diferencial positiva. AC: la magnitud plana representa la ganancia de pequena senal; la caida y el cambio de fase reflejan las capacitancias. Una fase de +180 grados equivale a -180 grados.

![Esquematico editable exportado por Xschem](OPAMP_1STAGE.svg)

![Barrido DC](dc.svg)

![Transitorio](transitorio.svg)

![Respuesta AC](ac.svg)