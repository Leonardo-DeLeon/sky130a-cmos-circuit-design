# Actividad 8 · NAND4 SKY130A

**COMPLETO.** Página 1 del PDF oficial. La actividad 8 exige dimensionamiento
de transistores y aplica el flujo general de ocho pasos. Se conservó la
topología NAND4 y las dimensiones originales de los ocho MOS.

## Revisión de la fuente y adaptación de la copia

El esquemático local es idéntico por SHA-256 al de la auditoría de Work.
En el original, cuatro PMOS en paralelo conducen de VDD a Z y cuatro NMOS
en serie conducen de Z a GND en el orden de puerta A, B, C, D. Los NMOS
tenían el cuerpo en el nodo global 0 y el extremo inferior de la pila en el
puerto GND. Los PMOS tenían cuerpo en VDD. El banco antiguo fijaba GND a 0,
usaba TT, 1.8 V y flancos de 100 ps. No incluía una carga externa explícita.
Work guardó 512/512 intervalos aprobados con un banco adicional de 10 fF.

La copia NAND4.sch conecta los cuerpos NMOS al puerto GND, utiliza etiquetas
locales para VDD y renombra la salida Z a Y junto con su símbolo. Se conserva
W=1 µm, L=0.15 µm, nf=1 y mult=1 en los ocho MOS de 1.8 V. A GND=0, la
máxima diferencia original/copia en DC y transitorio fue
1.76e-10 V bajo el banco comparativo. Los originales y las
evidencias históricas se conservaron.

## Dimensionamiento

Como estimación lineal de primer orden, R_ON es proporcional a L/W. La pila
de cuatro NMOS de 1 µm equivale en este modelo a un NMOS de W=0.25 µm a
igual L. Frente al NMOS de 0.42 µm del inversor verificado, la resistencia
estimada es 4·0.42/1 = 1.68 veces la del inversor. Una referencia para
igualar esa resistencia ideal usa 4·0.42 = 1.68 µm por NMOS y 0.42 µm por
PMOS, con L=0.15 µm en ambos tipos. En el peor caso de subida solo conduce
un PMOS. Los PMOS originales de 1 µm ofrecen aproximadamente 2.38 veces el
ancho del PMOS de referencia y aumentan la capacitancia de puerta y de unión.
Las resistencias reales dependen de las tensiones internas de la pila,
efecto de cuerpo y modelo. El retardo depende también de qué entrada cambia
y de la carga inicial de los tres nodos intermedios.

La simulación mide resistencia efectiva como 50 mV / I con la descarga
activada. Retardos al cruce de 0.9 V, con los tres pines restantes a 1.8 V.
En el inversor se midió únicamente A.

| Versión | R efectiva a 50 mV (kΩ) | tPLH máx. (ps) | tPHL máx. (ps) |
|---|---:|---:|---:|
| original | 2.741 | 125.67 | 111.62 |
| NAND4_pre | 2.741 | 125.67 | 111.62 |
| dimension_ref | 1.564 | 322.43 | 75.40 |
| inversor_ref | 1.961 | 154.50 | 77.07 |
| NAND4_post | 2.739 | 133.24 | 118.43 |

La variante más ancha en NMOS reduce la resistencia y cambia el balance
subida/bajada. El PDF no fija un objetivo de retardo. Se eligió el diseño
original porque cumple los niveles, evita ensanchar la pila y conserva su
respuesta de subida. La referencia de dimensionamiento es una comparación
simulada y no forma parte del layout final. No se declara un óptimo de área
o velocidad. Se preservan las diferencias de AD, AS, PD y PS calculadas
por extracción y su contribución a la carga física.

## Condiciones, tabla y resultados

SKY130A TT, 1.8 V, 27 °C, carga externa de 10 fF y Ngspice 47. Barridos DC
de 0 a 1.8 V con paso 5 mV, una entrada por barrido y las otras tres fijas
todas en bajo o todas en alto. Los 16 puntos de operación se ejecutaron
por separado en tabla_op.spice. Transitorio PWL con rampas de 100 ps,
paso solicitado de 10 ps e intervalos de 20 ns, más pulsos dedicados a
retardos. Los estados estables se evaluaron con LOW ≤ 0.36 V y
HIGH ≥ 1.44 V. No se aplicó ese criterio durante flancos. El rango
transitorio pre fue [-0.04537846167287, 1.898561249386] V y extraído
[-0.04439287147803, 1.898553358385] V. AC no aplica a la verificación lógica.

| ABCD | Y | DC pre (V) | DC post (V) | Trans. pre (V) | Trans. post (V) |
|---|---:|---:|---:|---:|---:|
| 0000 | 1 | 1.8 | 1.8 | 1.8 | 1.8 |
| 0001 | 1 | 1.8 | 1.8 | 1.8 | 1.8 |
| 0010 | 1 | 1.8 | 1.8 | 1.8 | 1.8 |
| 0011 | 1 | 1.8 | 1.8 | 1.8 | 1.8 |
| 0100 | 1 | 1.8 | 1.8 | 1.8 | 1.8 |
| 0101 | 1 | 1.8 | 1.8 | 1.8 | 1.8 |
| 0110 | 1 | 1.8 | 1.8 | 1.8 | 1.8 |
| 0111 | 1 | 1.8 | 1.8 | 1.8 | 1.8 |
| 1000 | 1 | 1.8 | 1.8 | 1.799999 | 1.799999 |
| 1001 | 1 | 1.8 | 1.8 | 1.799999 | 1.799998 |
| 1010 | 1 | 1.8 | 1.8 | 1.799992 | 1.799991 |
| 1011 | 1 | 1.8 | 1.8 | 1.799995 | 1.799994 |
| 1100 | 1 | 1.8 | 1.8 | 1.799983 | 1.79998 |
| 1101 | 1 | 1.8 | 1.8 | 1.79999 | 1.799988 |
| 1110 | 1 | 1.8 | 1.8 | 1.799943 | 1.799935 |
| 1111 | 0 | 3.409656e-06 | 3.406682e-06 | 3.412523e-06 | 3.407958e-06 |

## Matriz de los ocho pasos del PDF

| Paso | Evidencia de la revisión final | Estado |
|---|---|---|
| 1. Xschem | NAND4.sch, NAND4.sym, NAND4_xschem.spice y su log. | Cumplido |
| 2. Ngspice y dimensionamiento | pre.spice, tabla_op.spice, logs, gráficas, cálculo de pila, resistencia y retardos. | Cumplido |
| 3. Magic | NAND4.mag. Dos filas activas, conexiones de pozo y sustrato y siete pines. | Cumplido |
| 4. DRC | magic.log, drc(full), cero violaciones. Los intentos 1 y 2 guardan los recintos observados y corregidos del contacto de pozo. | Cumplido |
| 5. Extracción | NAND4.ext, extraido_lvs.spice y parasitos.spice con 27 capacitancias positivas. Extracción capacitiva. | Cumplido |
| 6. Post-layout | post.spice, tablas, logs y gráficas de comparación bajo las mismas condiciones. | Cumplido |
| 7. LVS | lvs.out con coincidencia única. dispositivos_lvs.csv coteja modelo, W/L, puerta, cuerpo y multiplicidad de los ocho MOS. Se admite intercambio D/S para dispositivos simétricos. | Cumplido |
| 8. GDSII y KLayout | NAND4.gds y klayout.log. Se comprobó celda superior, capas, envolvente y los siete pines por sus marcadores físicos. | Cumplido |

## Reproducción y procedencia

Ejecutar `/usr/local/bin/ngspice -n -b BANCO.spice` desde una copia nueva
con los netlists incluidos. Magic usa verificar.tcl y sky130A.magicrc.
Netgen compara extraido_lvs.spice NAND4 y NAND4_ref.spice NAND4 con
sky130A_setup.tcl. La referencia se obtuvo activando las directivas del
subcircuito superior de Xschem. El comando de inspección KLayout está en
klayout.log. Respaldos y procedencia en trazabilidad.json y
@RESPALDO_HISTORICO@/etapa5_NAND4_20261124T021845Z/MANIFIESTO_SHA256.json. Las 188 entradas se cotejaron
byte a byte por SHA-256.
