# Actividad 11 · Decodificador 3 a 8 SKY130A

**COMPLETA · Etapa 8 · 2026-11-23 hora local, 2026-11-24 UTC.** DEC38 seleccionó exactamente una salida en cada uno de los ocho códigos ABC, antes y después de extraer parásitos. Pasaron 64/64 comprobaciones DC de nivel y 88/88 transiciones asentadas en ambos modelos. Magic obtuvo cero violaciones DRC y Netgen coincidencia única. KLayout verificó los trece puertos del GDSII principal. [Matriz de cumplimiento](MATRIZ.md)

## Arquitectura y celdas reutilizadas

`PREDEC_AB` genera `P0 = ¬A·¬B`, `P1 = ¬A·B`, `P2 = A·¬B` y `P3 = A·B` con dos INV y cuatro AND2. El nivel superior usa un INV para obtener ¬C y ocho AND2. Para cada término `Pi`, la salida par es `Y[2i] = Pi·¬C` y la impar es `Y[2i+1] = Pi·C`. DEC38 integra 3 INV y 12 AND2, con 78 MOS en total. [DEC38.sch](diseno/DEC38.sch) · [PREDEC_AB.sch](diseno/PREDEC_AB.sch) · [DEC38.sym](diseno/DEC38.sym) · [PREDEC_AB.sym](diseno/PREDEC_AB.sym)

| ABC | Única salida HIGH | ABC | Única salida HIGH |
|---|---|---|---|
| 000 | Y0 | 100 | Y4 |
| 001 | Y1 | 101 | Y5 |
| 010 | Y2 | 110 | Y6 |
| 011 | Y3 | 111 | Y7 |

Se conservaron ambos esquemáticos originales con sus modelos `sky130_fd_pr__nfet_01v8` y `sky130_fd_pr__pfet_01v8`, W/L = 0.42/0.15 µm, un dedo por MOS y cuerpos NMOS a GND y PMOS a VDD. La AND2 compacta es la revisión fechada 2026-10-19, implementada como NAND CMOS seguida de un inversor. La copia física de INV conserva los accesos a metal 2 verificados en la Etapa 7. En la copia AND2 se añadieron accesos a metal 2 y se conservaron las capas de dispositivo. Se comprobaron los manifiestos de AND2, INV, XNOR2 y MUX de 94, 40, 76 y 254 entradas, respectivamente. [Originales verificados](SHA256_ORIGINALES.txt)

## Simulación

Se usó `libs.tech/ngspice/sky130.lib.spice` en TT, VDD = 1.8 V, 27 °C, fuentes ideales de 0/1.8 V y ocho capacitores de 10 fF, uno de cada Y a GND. Los ocho casos DC se resolvieron en puntos de operación con fuentes fijas. Los transitorios cubrieron los 56 pares dirigidos de códigos distintos con flancos alineados, más 32 transiciones dirigidas de dos o tres bits con desfase entre sus inicios. El desfase es de 100 ps entre entradas cambiantes en orden A, B, C. Cada flanco PWL dura 150 ps, cada estado dura 8 ns y el paso máximo es 10 ps. [Banco](scripts/banco.py) · Plan de estímulos (referencia histórica)

El criterio de nivel asentado exige que la salida seleccionada esté entre 1.44 V y 1.85 V y las siete restantes entre −0.05 V y 0.36 V. El banco comprueba el nanosegundo previo a cada muestra de origen y destino. Las muestras quedan 1 ns antes del comienzo y 7 ns después del comienzo del primer flanco. El tiempo de asentamiento se mide desde ese comienzo hasta que todas las salidas alcanzan sus niveles finales de 20/80 % y los sostienen hasta la muestra. Las cargas, flancos y umbrales son decisiones de este banco. [Criterios y cálculo](scripts/evaluar.py)

| Medida | Pre-layout | Post-layout RC |
|---|---:|---:|
| Casos DC one-hot | 8/8 | 8/8 |
| Niveles DC correctos | 64/64 | 64/64 |
| Transiciones con origen y destino one-hot asentados | 88/88 | 88/88 |
| VOL máx. DC | 30.561 nV | 42.382 nV |
| VOH mín. DC | 1.799999986 V | 1.799999972 V |
| Corriente DC máxima de VDD | 304.868 pA | 304.789 pA |
| Peor tiempo de asentamiento | 0.667 ns | 1.854 ns |

El peor asentamiento pre-layout fue el caso 62, 001 → 110 desfasado. El peor post-layout fue el caso 66, 010 → 101 desfasado. Los máximos corresponden a casos distintos. Los cambios de retardo en una misma transición se conservan en el CSV comparativo. [Datos DC](20261124T035624Z_r03/comparacion_dc.csv) · [Comparación en transitorio](20261124T035624Z_r03/comparacion_tran.csv) · [Métricas](20261124T035624Z_r03/resultados_pre_post.json)

### Glitches durante la conmutación

El detector interpola los cruces de 0.9 V en las formas de onda. Registra activaciones de salidas ajenas al origen y al destino, reactivaciones del origen, pulsos prematuros del destino e intervalos con cero o varias salidas por encima de 0.9 V. El umbral de captura de transitorios es distinto de 1.44 V, que el banco usa para aceptar HIGH asentado. [Ventanas pre](20261124T035624Z_r03/pre_ventanas_onehot.csv) · [Ventanas post](20261124T035624Z_r03/post_ventanas_onehot.csv)

| Medida a 0.9 V | Pre-layout | Post-layout RC |
|---|---:|---:|
| Pulsos de salidas ajenas | 0 | 1 |
| Pico máximo de una salida ajena | 0.754 V | 0.915 V |
| Transiciones con ventana sin salidas activas | 88/88 | 84/88 |
| Mayor ventana sin salidas activas | 286.8 ps | 1056.7 ps |
| Transiciones con ventana de varias salidas activas | 0/88 | 5/88 |
| Mayor ventana con varias salidas activas | 0 ps | 135.0 ps |

El pulso post-layout ocurrió en **Y1 durante 000 → 011** con B y C alineadas. Comenzó 500.3 ps después del inicio de los flancos, duró 55.4 ps sobre 0.9 V y alcanzó 0.915 V. En la muestra asentada el mismo caso seleccionó Y3 y las demás salidas quedaron bajas. El comportamiento one-hot se verificó en régimen estable. Las ventanas medidas alrededor de los flancos son relevantes para el instante de muestreo. [Glitch Y1](20261124T035624Z_r03/glitch_mas_ancho.svg) · [Datos del pulso](20261124T035624Z_r03/post_glitches.csv) · [Transición de tres bits](20261124T035624Z_r03/transicion_000_111.svg) · [Mayor ventana sin salida activa](20261124T035624Z_r03/ventana_zero_hot_max.svg)

## Verificación física

La jerarquía usa columnas de metal 2 y pistas de metal 3 conectadas por via2. Las pistas de VDD y GND tienen 0.48 µm de ancho en M3. DEC38 expone A, B, C, Y0–Y7, VDD y GND en metal 2.

| Celda | DRC `drc(full)` | Envolvente GDSII | Layout |
|---|---:|---:|---|
| INV | 0 | 3.075 × 3.185 µm | INV.mag (referencia histórica) |
| AND2_COMPACT | 0 | 3.590 × 2.535 µm | AND2_COMPACT.mag (referencia histórica) |
| PREDEC_AB | 0 | 33.860 × 12.385 µm | [PREDEC_AB.mag](20261124T035624Z_r03/fisico_rev02/PREDEC_AB.mag) |
| DEC38 | 0 | 89.810 × 28.285 µm | [DEC38.mag](20261124T035624Z_r03/fisico_rev02/DEC38.mag) |

La extracción LVS conserva la jerarquía con estilo `ngspice()` y SPICE sin escalado. Para la simulación, Magic aplanó DEC38 en memoria y usó `extresist` con umbrales de exportación cero. El netlist resultante contiene 78 MOS, 534 resistencias y 497 entradas capacitivas, incluidos acoplamientos. Se preservan los trece puertos. [DRC](20261124T035624Z_r03/fisico_rev02/drc.log) · [Extracción LVS](20261124T035624Z_r03/fisico_rev02/DEC38_lvs.spice) · [Extracción RC](20261124T035624Z_r03/DEC38_parasitos.spice)

Netgen utilizó `sky130A_setup.tcl`. El setup permite permutar fuente y drenador, coteja W/L y excluye de LVS las propiedades de difusión como AD, AS, PD y PS. Netgen verificó AND2 como subcircuito de seis MOS. En PREDEC_AB comprobó las cuatro instancias AND2 y los MOS de los dos inversores, tras aplanar el par `INV/inver`. En DEC38 comprobó un PREDEC_AB, ocho AND2, los MOS de INV aplanado, 18 redes de nivel superior y trece puertos. Ambos informes concluyen coincidencia única y equivalencia de puertos. [Netgen DEC38](20261124T035624Z_r03/DEC38_lvs.out) · [Netgen PREDEC_AB](20261124T035624Z_r03/PREDEC_AB_lvs.out)

KLayout verificó las celdas superiores, las instancias, las capas de proceso, los marcadores M2 69/16 y el recuento de canales mediante la intersección de polisilicio y área activa. La inspección confirmó 13 puertos y 78 canales MOS en DEC38, y 8 puertos y 28 canales en PREDEC_AB. Las vistas muestran la predecodificación jerárquica y las ocho ramas de salida. [Vista DEC38](20261124T035624Z_r03/fisico_rev02/DEC38_klayout_intento02.png) · [Vista PREDEC_AB](20261124T035624Z_r03/fisico_rev02/PREDEC_AB_klayout_intento02.png) · [Inventario DEC38](20261124T035624Z_r03/fisico_rev02/DEC38_klayout_intento02.json) · [Inventario PREDEC_AB](20261124T035624Z_r03/fisico_rev02/PREDEC_AB_klayout_intento02.json)

| GDSII | SHA-256 inspeccionado |
|---|---|
| [DEC38.gds](20261124T035624Z_r03/fisico_rev02/DEC38.gds) | `3aed43757b2c096df9a715fa773fb59073857178e2d5562ba5a9580efdc0861a` |
| [PREDEC_AB.gds](20261124T035624Z_r03/fisico_rev02/PREDEC_AB.gds) | `ef16618a600b0e7dd530841ad12db5d3bdd6837e807c371f8709f0758f429add` |

## Trazabilidad y reproducción

- Revisión final `20261124T035624Z_r03/fisico_rev02`. Xschem generó la referencia a las 04:02 UTC, Ngspice finalizó el pre-layout a las 04:02, Magic completó DRC y extracciones a las 04:03, el post-layout terminó a las 04:05 y luego se ejecutaron LVS, exportación e inspección KLayout. Códigos de salida (referencia histórica) · [Log pre](20261124T035624Z_r03/DEC38_pre_tran.log) · [Log post](20261124T035624Z_r03/DEC38_post_tran.log)
- El primer intento de generación encontró una opción de Python ausente en Python 3.8. El segundo detectó en Xschem que los pines de alimentación del símbolo AND2 se declararon como bidireccionales en el símbolo nuevo y como entradas en el esquemático histórico. Se corrigió el símbolo y se repitieron netlist y simulación en la revisión 03. El esquemático AND2 conservó su SHA-256. Incidencia Python (referencia histórica) · Diagnóstico ERC (referencia histórica)
- El primer DRC del acceso Z de AND2 encontró una separación LI de 0.145 µm frente al mínimo de 0.17 µm. La revisión 02 desplazó el inicio del acceso cinco unidades internas, 0.025 µm. Se repitieron DRC y las etapas dependientes, todas con resultado favorable. DRC inicial (referencia histórica) · [DRC final](20261124T035624Z_r03/fisico_rev02/drc.log)
- El primer lanzamiento Windows devolvió `UtilBindVsockAnyPort:307: socket failed 1` en WSL. La inspección se repitió con interoperabilidad autorizada, en modo visor `-ne`, con preferencias desactivadas `-nc`, sobre los mismos GDSII. Intento inicial (referencia histórica) · Inspección válida (referencia histórica)
- Se usó `PDK_ROOT=/usr/local/share/pdk`, `PDK=sky130A`, open_pdks 1.0.607 (`1fa8856ba7699464219b3c76b5345153ae191149`), Xschem 3.4.8RC, Ngspice 47, Magic 8.3.681, Netgen 1.5.323 y KLayout 0.30.12. Se verificaron 32 entradas locales y 179 archivos SKY130A copiados al respaldo. [Entorno](SHA256_ENTORNO.txt) · [Respaldo local](SHA256_ORIGINALES.txt) · PDK respaldado (referencia histórica)

Desde la carpeta de la entrega, `bash scripts/reproducir.sh` ejecuta Xschem, Ngspice, Magic, Netgen y la exportación en una corrida fechada nueva. `bash scripts/klayout.sh RUTA_DE_LA_CORRIDA/fisico inspeccion` repite la inspección con la interoperabilidad WSL. El respaldo se encuentra en `@RESPALDO_HISTORICO@/etapa8_20261124T035624Z_DEC38`. [Manifiesto de entrega](SHA256SUMS.txt)
