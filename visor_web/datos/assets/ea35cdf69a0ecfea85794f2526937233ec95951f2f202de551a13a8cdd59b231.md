# Actividad 9 · NOR4 SKY130A

**COMPLETO.** Página 1 del PDF oficial. Se documentaron el dimensionamiento
de transistores y los ocho pasos del flujo. Y es alta solo para ABCD = 0000,
tanto en DC como en transitorio pre y post-layout.

## Revisión del original y de la corrección de Work

El esquemático local coincide con el de la auditoría de noviembre.
Los SHA-256 del original y de la copia de Work son
`c745d8148a440cbcfa2eda1e11fcac15c55b378116080ff2d360c929b9a701aa` y
`a5e4f2d99893b195dd86acb64a119328a23b4c4cd6896abe76e8e737a8f81ea7`, respectivamente.
El diff original_vs_Work.diff contiene cuatro tramos de cable y cuatro
símbolos de cuerpo. Xschem confirma que la corrección cambia el bulk de
los NMOS M1, M2, M6 y M8 de tierra global 0 a GND. Los cuerpos de los
cuatro PMOS permanecen en VDD. Se cotejaron D, G, S, B, modelos, W/L, nf y
mult. Con el puerto GND a 0, el cambio preserva el sesgo del banco antiguo.
En un uso jerárquico, el sustrato de los NMOS queda ligado al riel de la celda.

La revisión NOR4.sch deriva de la copia de Work. Usa etiquetas locales para
VDD y cambia Z por Y en símbolo y esquemático. El diff Work_vs_final.diff
registra ambas adaptaciones. Los netlists Xschem del original, Work y final
están incluidos. El arreglo eléctrico sigue siendo cuatro PMOS en serie
en el orden A, B, C, D de VDD a Y y cuatro NMOS en paralelo de Y a GND.
La diferencia máxima original/copia fue 2.67e-10 V a GND=0
en los barridos y transitorios comparativos. El banco histórico local
usaba TT, 1.8 V, flancos de 100 ps y ninguna carga externa explícita.
Work conserva 512/512 estados asentados aprobados en su banco de 10 fF.

## Dimensionamiento y carga

En primera aproximación lineal, R es proporcional a L/W. Cuatro PMOS
de 1 µm en serie equivalen a un PMOS de 0.25 µm a igual L, o
4·0.42/1 = 1.68 veces la resistencia ideal del PMOS del INV de 0.42 µm.
La variante de referencia usa 1.68 µm por PMOS para compensar la pila en
ese modelo y 0.42 µm por NMOS, ya que un solo NMOS basta para descargar.
Todos tienen L=0.15 µm y nf=mult=1. El modelo lineal omite el sesgo de los
nodos intermedios y el efecto de cuerpo.

Se midió R de subida como 50 mV / |I| con las entradas bajas y Y fijada
a 1.75 V. Los retardos se midieron al cruce de 0.9 V, moviendo una entrada
con las otras tres bajas. Para el inversor se midió la entrada A.
La capacitancia de entrada se estimó por la susceptancia a 1 MHz
(C = −Im[I de la fuente]/2πf), con entradas en DC=0, excitación AC de
una entrada a la vez y 10 fF en la salida. Es un valor efectivo dependiente
del sesgo y del banco. La capacitancia externa de salida se mantuvo en
10 fF para todas las comparaciones temporales. El post-layout añade
las capacitancias extraídas y utiliza la geometría de juntas de Magic.

| Variante | R de subida (kΩ) | tPLH máx. (ps) | tPHL máx. (ps) | C de entrada (fF) |
|---|---:|---:|---:|---:|
| original | 12.654 | 398.10 | 55.86 | 2.239–2.239 |
| NOR4_pre | 12.654 | 398.10 | 55.86 | 2.239–2.239 |
| dimension_ref | 7.425 | 248.47 | 121.63 | 2.650–2.650 |
| inversor_ref | 7.730 | 154.50 | 77.07 | 0.937–0.937 |
| NOR4_post | 12.651 | 437.63 | 59.23 | 2.339–2.370 |

La referencia P=1.68/N=0.42 acelera la subida y reduce la resistencia de
la pila, pero penaliza la bajada y eleva la carga de entrada.
Se eligieron los anchos originales de 1 µm en todos los MOS para preservar
la respuesta de descarga y la menor carga de entrada bajo este banco.
El PDF no impone un objetivo temporal ni un criterio que favorezca
minimizar el peor retardo. La elección conserva un diseño funcional y
documenta el compromiso entre ambas transiciones. La alternativa se guarda
como referencia simulada en NOR4_DIM_REF.sch.

## Tabla de verdad y condiciones

SKY130A TT, 1.8 V, 27 °C, Ngspice 47 y carga de 10 fF. Ocho barridos DC
por modo de 0 a 1.8 V en pasos de 5 mV. Se barrió una entrada con las otras
tres todas en bajo o todas en alto. Los 16 puntos DC de la tabla se
comprobaron además por separado. Transitorio PWL con rampas de 100 ps,
intervalos de 20 ns y paso solicitado de 10 ps. Criterios asentados:
LOW ≤ 0.36 V y HIGH ≥ 1.44 V. Los extremos transitorios completos fueron
[-0.04611150170156, 1.854430680126] V en esquema y
[-0.04294686087542, 1.851103507162] V en extracción. El pequeño análisis AC
anterior se empleó solo para medir capacitancia efectiva.

| ABCD | Y | DC pre (V) | DC post (V) | Trans. pre (V) | Trans. post (V) |
|---|---:|---:|---:|---:|---:|
| 0000 | 1 | 1.8 | 1.8 | 1.8 | 1.8 |
| 0001 | 0 | 2.130885e-07 | 2.129031e-07 | 2.621958e-07 | 2.150134e-07 |
| 0010 | 0 | 9.335198e-08 | 9.327032e-08 | 4.107964e-06 | 4.363465e-06 |
| 0011 | 0 | 2.189519e-09 | 2.187454e-09 | 2.762314e-06 | 2.823309e-06 |
| 0100 | 0 | 8.608742e-08 | 8.601155e-08 | 9.087347e-06 | 9.627662e-06 |
| 0101 | 0 | 2.275099e-09 | 2.273064e-09 | 3.279064e-10 | 4.069261e-10 |
| 0110 | 0 | 2.752749e-09 | 2.749954e-09 | 2.672243e-06 | 2.542473e-06 |
| 0111 | 0 | 1.076278e-09 | 1.07493e-09 | 1.2864e-10 | 4.880158e-09 |
| 1000 | 0 | 8.380589e-08 | 8.373125e-08 | 1.460619e-05 | 1.494214e-05 |
| 1001 | 0 | 2.359708e-09 | 2.356977e-09 | 3.526507e-10 | 5.953033e-10 |
| 1010 | 0 | 2.824544e-09 | 2.821567e-09 | 5.84256e-07 | 6.185415e-07 |
| 1011 | 0 | 1.081392e-09 | 1.080306e-09 | 1.291179e-10 | 1.268046e-10 |
| 1100 | 0 | 3.714645e-09 | 3.710714e-09 | 1.761783e-06 | 1.844063e-06 |
| 1101 | 0 | 1.142723e-09 | 1.141153e-09 | 1.354516e-09 | 5.223042e-09 |
| 1110 | 0 | 1.496678e-09 | 1.495041e-09 | 1.148202e-06 | 1.19237e-06 |
| 1111 | 0 | 7.315198e-10 | 7.30666e-10 | 4.558785e-10 | 1.596151e-09 |

## Matriz de los ocho pasos del PDF

| Paso | Evidencia | Estado |
|---|---|---|
| 1. Xschem | NOR4.sch, NOR4.sym, NOR4_xschem.spice, su log y los diffs de procedencia. | Cumplido |
| 2. Ngspice y dimensionamiento | pre.spice, tabla_op.spice, logs, graficas, resistencia, retardos y capacitancias de entrada. | Cumplido |
| 3. Magic | NOR4.mag. Fila PMOS en serie, fila NMOS en paralelo, contactos de pozo a VDD y sustrato a GND, siete pines visibles. | Cumplido |
| 4. DRC | magic.log, drc(full), cero violaciones. | Cumplido |
| 5. Extracción | NOR4.ext, extraido_lvs.spice y parasitos.spice con 23 capacitancias positivas. Alcance capacitivo. | Cumplido |
| 6. Post-layout | post.spice, tablas, formas de onda y gráficas bajo las mismas condiciones que el esquema. | Cumplido |
| 7. LVS | lvs.out, coincidencia única. dispositivos_lvs.csv coteja G/B, modelo, W/L, nf, mult y D/S como par permutable. | Cumplido |
| 8. GDSII y KLayout | NOR4.gds y klayout.log. Se comprobaron celda superior, capas, envolvente y A, B, C, D, Y, VDD y GND por sus marcadores de puerto. | Cumplido |

## Reproducción

Ejecutar `/usr/local/bin/ngspice -n -b BANCO.spice` desde una copia nueva.
Magic usa verificar.tcl con sky130A.magicrc. Netgen compara
extraido_lvs.spice NOR4 con NOR4_ref.spice NOR4 usando sky130A_setup.tcl.
La referencia activa la directiva subckt superior que Xschem deja comentada.
El comando de KLayout consta en el log. El primer intento desde la sandbox
falló por el socket de interoperabilidad WSL. La inspección posterior
se ejecutó con la autorización específica y conserva el SHA-256 del GDSII.

Respaldo verificado de 188 entradas: @RESPALDO_HISTORICO@/etapa6_NOR4_20261124T024313Z/MANIFIESTO_SHA256.json.
Los originales mantienen sus hashes. Las revisiones, fuentes y resultados
se encuentran en trazabilidad.json y SHA256SUMS.txt.
