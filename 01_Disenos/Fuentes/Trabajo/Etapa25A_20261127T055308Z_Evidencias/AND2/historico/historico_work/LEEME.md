# AND2 compacta — SkyWater SKY130A

Función: **Z = A AND B**. NAND CMOS de dos entradas seguida de un inversor, con seis transistores de 1.8 V. Puertos: **A B Z VDD GND**.

## Diseño y compactación

- W = **0.42 µm**, L = **0.15 µm** en los seis dispositivos.
- Filas de difusión continuas con tres puertas cada una. El orden permite compartir difusión entre NAND e inversor.
- Cuerpos PMOS conectados a VDD y cuerpos NMOS a GND mediante contactos físicos propios.
- Entradas en metal 1; salida en interconexión local. Se evita metal 2.
- Envolvente Magic: **2.820 × 2.130 µm = 6.0066 µm²**.
- Envolvente de todos los polígonos GDS: **2.820 × 2.150 µm = 6.0630 µm²**. La diferencia corresponde a NPC generado en la exportación.

Se compactaron los pads de entrada, los contactos de cuerpo y la separación entre NAND e inversor usando DRC completo. Se mantuvo el ancho mínimo de canal para reglas de periferia, sin excepciones de celdas estándar. Es una solución compacta comprobada; no se ha demostrado un mínimo global entre todas las topologías. Se prioriza área, sin una especificación de velocidad o fuerza de salida.

Reglas de referencia: [SkyWater SKY130 — Periphery Rules](https://skywater-pdk.readthedocs.io/en/main/rules/periphery.html). PDK instalado: `/usr/local/share/pdk/sky130A`.

## Verificaciones

- Magic 8.3.681, `drc(full)`: **0 errores**.
- Netgen 1.5.323: **Circuits match uniquely**, sin errores de propiedades, comparado contra la referencia exportada por Xschem.
- Exportación GDS y reimportación en una celda independiente: **DRC = 0 y LVS correcto**.
- Ngspice sobre el layout con capacitancias extraídas: **15 combinaciones aprobadas y 255 muestras correctas**.

Condiciones: VDD = 1.8 V; carga = 10 fF; flancos = 0.1 ns; esquinas TT, SS, FF, SF y FS; temperaturas −40, 27 y 125 °C. Cada simulación recorre las 16 transiciones ordenadas entre los cuatro estados (incluidas permanencias). Cada estado dura 20 ns y se mide a los 15 ns. Alto requerido > 1.44 V; bajo requerido < 0.36 V.

| A | B | Z |
|---|---|---|
| 0 | 0 | 0 |
| 0 | 1 | 0 |
| 1 | 0 | 0 |
| 1 | 1 | 1 |

La extracción incluye capacitancias y áreas/perímetros de las uniones. No incluye resistencias distribuidas de interconexión. Estas pruebas no equivalen a sign-off de fabricación ni a caracterización completa de tiempos. No se verificaron densidad a escala de chip ni barrido de alimentación.

## Archivos

- `AND2_COMPACT.mag`: layout editable en Magic.
- `AND2_COMPACT.gds`: layout exportado.
- `AND2_COMPACT.sch`: esquema Xschem; las etiquetas conectan nodos con el mismo nombre.
- `AND2_REFERENCE.spice`: referencia exportada desde Xschem.
- `AND2_COMPACT.spice`: extracción para LVS.
- `AND2_POST.spice`: extracción con capacitancias para simulación.
- `AND2_layout.png` y `AND2_simulacion.png`: vistas del resultado.
- `magic.log`, `AND2_lvs.out`, `gds_roundtrip.log`, `GDS_lvs.out`: verificaciones físicas y eléctricas.
- `simulation_results.json`, `POST_*.spice` y `POST_*.log`: bancos de prueba y resultados.
- `SHA256.json`: huellas de los archivos entregados.

## Abrir y repetir

En Ubuntu, desde esta carpeta:

```bash
bash abrir_magic.sh
xschem --rcfile /usr/local/share/pdk/sky130A/libs.tech/xschem/xschemrc AND2_COMPACT.sch
```

Repetir DRC y LVS:

```bash
bash verificar.sh
```

Repetir las 15 simulaciones y LVS:

```bash
python3 validate.py
```

Comprobar de nuevo el GDS exportado:

```bash
python3 finish.py
```

Regenerar layout, esquema y todas las verificaciones:

```bash
python3 check_all.py
```

Los archivos de las compuertas anteriores se conservaron intactos.
