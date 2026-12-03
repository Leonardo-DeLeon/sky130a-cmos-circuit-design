# Limitaciones técnicas

## Lógica y temporización

Las tablas asentadas y los criterios temporales corresponden a los bancos y cargas declarados en cada ficha. Las transiciones de entradas simultáneas pueden producir hazards. DEC38 presenta intervalos zero-hot y multi-hot durante cambios de ABC. En r03 post RC se midieron hasta 1,056.719 ps zero-hot y 135.027 ps multi-hot. Los registros del sumador, comparadores y XNOR muestran pulsos propios de sus recorridos de propagación. El contador acredita 46 capturas nominales históricas con reloj de 26 ns. La Etapa 26 cotejó un subconjunto de cinco capturas por modelo a 9 ns de cada flanco. Utiliza la evidencia de la revisión para discutir carga, umbrales, reset y ventanas de muestreo. [Demostración](GUIA_DEMOSTRACION_27_ACTIVIDADES.md)

## Analógicos

Los valores de ganancia, punto de polarización, impedancias y estabilidad corresponden a los ensayos indicados. OPAMP_2STAGE dio 79.879 dB, 10.964 MHz de cruce y 69.092° de margen post RC a 100 fF, frente a 58.04° con 1 pF. En RING5 se conservó oscilación interna con 50 y 100 fF, mientras OUT perdió excursión 10–90 %. La validación académica cubre las condiciones ensayadas y carece de calificación de fabricación.

## H-25A-01 · RING5 · Abierto, clasificación B

A 1.8 V hubo excursiones de polaridad inversa de VGS y VDS con la referencia D/G/S/B del modelo.

| Condición | Magnitud máxima VGS | Magnitud máxima VDS |
|---|---:|---:|
| Nominal 1.80 V pre-layout | 1.936780 V | 1.936780 V |
| Nominal 1.80 V post RC | 1.888187 V | 1.885349 V |
| Estrés 1.85 V pre-layout | 1.987144 V | 1.987144 V |
| Estrés 1.85 V post RC | 1.938291 V | 1.935361 V |

Las ventanas publicadas de validez SPICE para NMOS abarcan VGS y VDS de 0 a +1.95 V y para PMOS de −1.95 a 0 V. Las excursiones nominales cruzan el extremo de 0 V. En el ensayo pre-layout a 1.85 V, el extremo excede 1.95 V por 37.144 mV. En la convención de cuerpo y fuente declarados, VBS permaneció en su ventana publicada. La rama inversa de BSIM4 y la comprobación diagnóstica de VBD de 25B dejan indeterminadas la exactitud de esas excursiones y su consecuencia física. La evidencia disponible carece de una calificación de fiabilidad para fabricación. Se conservaron las mediciones instrumentadas de 25A y la evaluación D/S de 25B. La prueba nueva de 26 usó TT, 1.8 V, 27 °C y 10 fF.
[Modelo SkyWater](https://skywater-pdk.readthedocs.io/en/main/rules/device-details.html)
