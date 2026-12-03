# NOR2 compacta — SkyWater SKY130A

Función: **Z = NOT (A OR B)**. Dos PMOS en serie y dos NMOS en paralelo.
Puertos del layout y del SPICE extraído: **A B Z VDD GND**.

## Resultado verificado

- Magic 8.3.681, estilo `drc(full)`: **0 errores**.
- Netgen 1.5.323: **Circuits match uniquely**, sin errores de propiedades.
- El GDS exportado se volvió a importar: **DRC = 0 y LVS correcto**.
- Cuatro transistores, seis redes, incluyendo el nodo interno de la serie PMOS.
- W = **0.42 µm** y L = **0.15 µm** en los cuatro dispositivos de 1.8 V.
- Cuerpos PMOS a VDD y cuerpos NMOS a GND, con contactos físicos propios.
- Envolvente de las capas de Magic: **2.130 × 2.055 µm = 4.37715 µm²**.
- Envolvente de todos los polígonos del GDS: **2.130 × 2.075 µm = 4.41975 µm²**. La capa NPC generada en la exportación explica los 0.020 µm adicionales.

## Compactación

Difusión compartida entre los PMOS en serie y entre los NMOS en paralelo; puertas de polisilicio continuas entre ambas filas; contactos de cuerpo laterales; una sola pista de metal 1 une los extremos de la red NMOS a GND. El contacto central NMOS pertenece a Z: el cruce con metal 1 no tiene vía.

Se ajustaron separaciones hasta los límites comprobados de esta distribución: difusión/contacto de cuerpo de 0.27 µm, separación de polisilicio de 0.21 µm entre los pads y ancho mínimo del pozo de 0.84 µm. La anchura de canal de 0.42 µm sigue las reglas de periferia, sin utilizar excepciones de celdas estándar.

Esta es una solución compacta verificada; no se ha demostrado que sea el mínimo global entre todas las topologías posibles. Se priorizó área, sin una especificación de velocidad o fuerza de salida.

Referencia de reglas: [SkyWater SKY130 — Periphery Rules](https://skywater-pdk.readthedocs.io/en/main/rules/periphery.html). La comprobación efectiva se hizo con el PDK instalado en `/usr/local/share/pdk/sky130A`.

## Simulación del layout

Ngspice, alimentación de 1.8 V, carga de salida de 10 fF a tierra y flancos de entrada de 0.1 ns. Se simularon TT, SS, FF, SF y FS a −40, 27 y 125 °C: **15 simulaciones aprobadas, 255 muestras comprobadas**.

Cada simulación recorre las 16 transiciones ordenadas posibles entre los cuatro estados, incluidas las permanencias. Cada estado dura 20 ns; se verifica la salida 15 ns después del comienzo de cada intervalo. Criterios: alto > 1.44 V y bajo < 0.36 V.

| A | B | Z esperada |
|---|---|---|
| 0 | 0 | 1 |
| 0 | 1 | 0 |
| 1 | 0 | 0 |
| 1 | 1 | 0 |

La extracción incluye capacitancias y áreas/perímetros de las uniones. No incluye una extracción distribuida de resistencias de interconexión. Las pruebas verifican la función en estas condiciones; no constituyen una caracterización completa de tiempos ni un sign-off de fabricación. No se hizo barrido de alimentación ni comprobación de densidad de un chip completo.

## Archivos principales

- `NOR2_COMPACT.mag`: layout editable en Magic.
- `NOR2_COMPACT.gds`: layout exportado.
- `NOR2_COMPACT.sch`: copia compacta del esquema para Xschem, con cuerpos NMOS conectados al puerto GND.
- `NOR2_REFERENCE.spice`: referencia exportada por Xschem para LVS.
- `NOR2_COMPACT.spice`: extracción para LVS.
- `NOR2_POST.spice`: extracción con capacitancias para simulación.
- `POST_tt_27.spice`: banco de prueba nominal; los otros bancos cubren las demás esquinas y temperaturas.
- `NOR2_layout.png` y `NOR2_simulacion.png`: vistas del resultado.
- `magic.log`, `NOR2_lvs.out`, `gds_roundtrip.log`, `GDS_lvs.out`: evidencia de verificaciones.
- `simulation_results.json` y `POST_*.log`: resultados de simulación.

## Abrir en Ubuntu

Desde esta carpeta:

```bash
bash abrir_magic.sh
```

Para abrir el esquema:

```bash
xschem --rcfile /usr/local/share/pdk/sky130A/libs.tech/xschem/xschemrc NOR2_COMPACT.sch
```

Para repetir DRC, extracción y LVS:

```bash
bash verificar.sh
```

Para repetir la simulación nominal:

```bash
ngspice -b POST_tt_27.spice
```

Los originales `NOR.sch`, `INV.mag` y `NAND2.mag` permanecen intactos.
