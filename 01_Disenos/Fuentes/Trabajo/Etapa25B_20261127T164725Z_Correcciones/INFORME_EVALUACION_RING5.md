# Evaluación complementaria de RING5 · H-25A-01

**Clasificación B — Evidencia todavía insuficiente para determinar la consecuencia física y la exactitud del modelo durante las excursiones.** RING5 acredita oscilación y estimación de retardos para el PDF, página 2 §IV, con la limitación de aplicabilidad SPICE en los pasos 2 y 6 de la página 1. H-25A-01 continúa abierto. La evidencia actual tampoco constituye un criterio para exigir un rediseño. Se revisó la referencia `20261127T035756447924365Z_principal` con la adquisición previamente verificada a 0.5 ps. [Informe de la Etapa 25A](../Etapa25A_20261127T055308Z_Evidencias/INFORME_TENSIONES_RING5.md) · [Huellas de las fuentes usadas](Registros/RING5_REFERENCIAS.sha256)

## Alcance documentado de los modelos

Los intervalos publicados corresponden a `sky130_fd_pr__nfet_01v8` y `sky130_fd_pr__pfet_01v8`. La convención usa los terminales D, G, S y B declarados en el subcircuito. Así, VGS = VG − VS, VDS = VD − VS y VBS = VB − VS. Para la otra difusión se usan VGD = VG − VD y VBD = VB − VD.

| Modelo de 1.8 V | VGS publicado (V) | VDS publicado (V) | VBS publicado (V) |
|---|---:|---:|---:|
| NMOS | 0 a +1.95 | 0 a +1.95 | −1.95 a +0.30 |
| PMOS | −1.95 a 0 | −1.95 a 0 | −0.10 a +1.95 |

Estas son ventanas publicadas de validez SPICE. La documentación remite a la especificación de modelos 002-21997 para detalles adicionales. La ficha pública ofrece los dibujos de sección transversal de los dispositivos y omite una calificación de las formas de onda repetitivas de este oscilador. [SkyWater Device Details, NMOS](https://skywater-pdk.readthedocs.io/en/main/rules/device-details.html) · [Texto oficial de ambos modelos](https://github.com/google/skywater-pdk/blob/main/docs/rules/device-details.rst)

## Evidencia eléctrica existente

| VDD | Modelo | Máx. magnitud VGS (V) | Máx. magnitud VDS (V) | Máx. magnitud VBS (V) | Dispositivos fuera del intervalo fijo VGS / VDS |
|---:|---|---:|---:|---:|---:|
| 1.80 V | Pre | 1.936780 | 1.936780 | 0.000000 | 12 / 12 |
| 1.80 V | Post RC | 1.888187 | 1.885349 | 0.050401 | 12 / 15 |
| 1.85 V | Pre | 1.987144 | 1.987144 | 0.000000 | 12 / 12 |
| 1.85 V | Post RC | 1.938291 | 1.935361 | 0.053936 | 12 / 15 |

A 1.8 V, el exceso frente al extremo de 0 V se repite en régimen estacionario y las magnitudes permanecen bajo 1.95 V. Los márgenes mínimos de magnitud son 13.220 mV en pre y 61.813 mV en RC, ambos determinados por VGS. A 1.85 V el extremo pre excede 1.95 V en 37.144 mV. En esa condición pre hubo cinco pares MOS–VGS y cinco pares MOS–VDS sobre 1.95 V en la polaridad de operación, con ocurrencias después del arranque. VBS, medido respecto al terminal S declarado, permaneció en el intervalo publicado en los cuatro casos. La revisión de convergencia de 25A conservó la observación al cambiar de paso y entre trap y Gear. [Extremos y tiempos de 25A](../Etapa25A_20261127T055308Z_Evidencias/RING5_TENSIONES_TERMINALES.csv)

## Inversión D/S y junturas del cuerpo

Un VDS negativo en NMOS o positivo en PMOS indica que, momentáneamente, el terminal dibujado como drenador pasa al lado de fuente para el canal. Ngspice BSIM4 normaliza la polaridad por tipo y selecciona una rama inversa cuando su VDS interno es negativo. En esa rama cambia las referencias de control a VGD y VBD. D y S físicos siguen siendo los terminales de la extracción. Las difusiones comparten el tipo de dopado dentro de cada MOS y la geometría básica admite conducción en ambos sentidos. Áreas, perímetros, resistencias, capacitancias de juntura y ruteo pueden diferir entre ambos lados. La rama de canal inversa y la aceptación de una permutación por LVS tienen un alcance diferente de la equivalencia dinámica o la validez de ajuste del PDK. Las tarjetas TT locales exponen D G S B, modelo BSIM4 4.5 y `capmod=2`. [Código Ngspice BSIM4](https://github.com/ngspice/ngspice/blob/master/src/spicelib/devices/bsim4/b4ld.c) · [UC Berkeley BSIM4](https://bsim.berkeley.edu/models/bsim4/)

En las dos junturas de NMOS la difusión n es cátodo y el cuerpo p es ánodo. VBS o VBD positivos polarizan la juntura respectiva en directa. Para PMOS la difusión p es ánodo y el pozo n es cátodo. VBS o VBD negativos son el signo de directa. El voltaje indica la polarización y los CSV disponibles no registran corriente de juntura, carga inyectada ni recuperación. En el modelo pre nominal, VBS = 0 en los 16 MOS, mientras el extremo VBD directo llega a +0.117210 V en NMOS y −0.136780 V en PMOS. En RC nominal los extremos directos de VBD son +0.068284 V y −0.089914 V respectivamente. Al revisar solo los ocho instantes de máxima inversión de VDS, el PMOS pre presenta VBD −0.136780 V en nominal y −0.137144 V a 1.85 V. En la referencia de canal con D como fuente, esas dos polarizaciones superan los 0.10 V directos del intervalo VBS publicado para PMOS. Se trata de una comprobación diagnóstica con el terminal intercambiado. La ficha citada no publica un límite VBD independiente. [Contraste de terminales en ocho instantes](Registros/RING5_REFERENCIA_D_S.csv)

## Excursiones de compuerta y fiabilidad

El acoplamiento entre compuerta, drenador y fuente durante flancos rápidos ofrece un mecanismo consistente con los sobreimpulsos y subimpulsos de nodos de un anillo. Los nodos internos alimentan a la vez compuertas de la etapa siguiente. Las capacitancias intrínsecas y de solape existen en pre-layout y la red RC distribuida añade resistencias y capacitancias de interconexión y cambios de referencia local. La menor magnitud observada en el caso RC es compatible con ese mecanismo. Atribuir un porcentaje a cada capacitancia requeriría separar acoplamientos, lo cual queda fuera de esta evidencia. VGS negativo de NMOS o positivo de PMOS presenta una polaridad de compuerta de apagado respecto a S. Evaluar estrés de óxido requiere considerar también VGD, la polarización efectiva, duración, repetición y temperatura. Interpretar la juntura requiere conocer su corriente. [UC Berkeley BSIM4, modelo capacitivo y de junturas](https://bsim.berkeley.edu/models/bsim4/)

La convergencia numérica apoya la existencia de las excursiones en el modelo utilizado. El valor de 1.987144 V excede el intervalo del modelo en la polaridad de operación, y las inversiones nominales quedan fuera de los intervalos publicados en la convención fija D/S. Una especificación del fabricante sobre validación en conducción inversa y sobre límites de fiabilidad dependientes de tiempo y ciclo de trabajo sería necesaria para traducir estas observaciones en una calificación física. La evidencia tampoco permite atribuir daño, exigir una modificación física o declarar cubierto el régimen inverso por el modelo. Se mantuvieron la revisión y los ensayos históricos. Se usaron únicamente puntos y resúmenes de los CSV instrumentados, con cero simulaciones nuevas de RING5.
