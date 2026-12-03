# Etapa 14 · Latch SR CMOS

**COMPLETA · Actividad 17 de SKY130A.** La revisión definitiva pasó 15 de 15 ventanas funcionales antes y después del layout. Magic obtuvo DRC=0, Netgen informó coincidencia única y KLayout comprobó el GDSII principal y el de la reproducción independiente. Las corridas se ejecutaron el 23–24 de noviembre de 2026, hora de Chihuahua (24 de noviembre UTC). [Matriz de cumplimiento](MATRIZ.md)

## Requisitos y procedencia

La actividad 17 exige «Memoria básica, estados y condiciones de operación» en la p. 1, §2.III. El §1 de esa página fija el flujo general de ocho pasos. La p. 2 contiene proyectos analógicos. El metadato de creación es 2026-11-23 09:20:59 UTC−07:00 y el SHA-256 es `bbdde7a0815a6c6e3df0b8aeac725788554c836102cd0115417d5423d5420fa7`. Las dos páginas fueron legibles. El PDF no fija retardos, niveles lógicos, tamaño de carga ni duración mínima de HOLD. Se aplicaron las condiciones de la Etapa 14 y los criterios de medición descritos abajo. [Alcance del PDF docente](<../../../../../../04_Documentacion/REQUISITOS_PDF.md>)

La búsqueda por nombre y contenido en `.xschem`, `magic_practicas`, `projects` y `documentacion_sky130` no encontró una implementación reutilizable del latch. Se seleccionó la NOR2 de 0.42/0.15 µm de la actividad 3. Su historia vincula DRC=0, LVS y simulaciones al layout que se copió, y la inspección previa de KLayout al GDSII con huella `9d975c2fc6af3c42e0c2f5131c90156db9a3baaea98bfd4afbf1dbdcdb69398e`. Su símbolo procede de la Etapa 3, cuyo esquemático NOR2 tiene la misma huella que el de la actividad 3. Se comprobaron 85 entradas del manifiesto de NOR2 y 59 del manifiesto de la Etapa 3. Los netlists de referencia y extraído confirman que los PMOS tienen cuerpo a VDD y los NMOS a GND. La revisión histórica de W=1 µm quedó fuera de la selección. [Cierre de NOR2](<../../../../Magic/NOR2_COMPACT/etapa1_20261123T221824Z/INFORME.md>) · [Verificación de NOR2](<../../../../Magic/etapa14_20261124T065355Z_LATCH_SR/referencias/NOR2_etapa1_verificacion.log>) · [Verificación del símbolo](<../../../../Magic/etapa14_20261124T065355Z_LATCH_SR/referencias/NOR2_simbolo_etapa3_verificacion.log>)

## Esquemático y layout

El latch asíncrono usa dos copias de `NOR2_COMPACT`. La NOR izquierda recibe R y Qbar y genera Q. La derecha recibe S y Q y genera Qbar. En cada instancia, A recibe su entrada externa y B la realimentación. La interfaz de NOR2 es `A B Z VDD GND`. El símbolo del latch, su netlist, la instancia de banco, los números de puerto de Magic y las interfaces SPICE usan `S R Q Qbar VDD GND`. S y R son activos en HIGH. Los puertos físicos S/R están en M1, Q/Qbar en M3 y VDD/GND en M2. El layout tiene envolvente de 6.530 × 3.710 µm y las dos NOR2 se colocaron con la misma orientación y una separación de 4 µm entre orígenes. Las realimentaciones van por bordes opuestos en M3 y bajan a los accesos M1 de B mediante M2. Los rieles comunes M2 conectan las fuentes y taps de ambas NOR2. Esquemático (referencia histórica) · Vista Xschem (referencia histórica) · Símbolo (referencia histórica) · Layout (referencia histórica) · Subcelda (referencia histórica)

```text
Q    = NOT(R OR Qbar)
Qbar = NOT(S OR Q)
```

| S | R | Q | Qbar | Operación |
|---:|---:|---:|---:|---|
| 0 | 0 | Q previo | Qbar previo | HOLD tras un estado válido |
| 1 | 0 | 1 | 0 | SET |
| 0 | 1 | 0 | 1 | RESET |
| 1 | 1 | 0 | 0 | Condición prohibida. Su liberación simultánea es indeterminada. |

## Banco y resultados eléctricos

Ambas corridas usaron la esquina TT de `sky130.lib.spice`, VDD de 1.8 V, 27 °C, dos cargas externas de 10 fF a GND y flancos PWL lineales de 100 ps. El transitorio de 2550 ns usó paso máximo de 20 ps, `reltol=1e-5`, `abstol=1e-13` y `vntol=1e-7`. Las ventanas verifican simultáneamente S, R, Q y Qbar con LOW ≤ 0.54 V y HIGH ≥ 1.26 V. Se comprueban todas las muestras dentro de cada intervalo tras dejar un margen para el asentamiento. Los retardos se interpolan entre muestras con umbral de 0.90 V de entrada y salida. Se midieron dos SET y tres RESET desde un estado previo válido. El punto de operación DC complementario usó cuatro instancias, con entradas 00, 10, 01 y 11 fijadas por fuentes. El modelo y los estímulos de pre y post son iguales y la segunda simulación incorpora la extracción RC. Banco Xschem (referencia histórica) · Vista del banco (referencia histórica) · Banco pre (referencia histórica) · Banco post (referencia histórica) · Ventanas pre (referencia histórica) · Ventanas post (referencia histórica)

RESET se aplicó a 10 ns y se liberó a 20 ns. SET se aplicó a 1020 ns y se liberó a 1030 ns. Se verificaron 998.8 ns de HOLD por estado, con 49 940 muestras por ventana y modelo. En los dos HOLD largos el nivel bajo más alto fue 0.051 µV pre y 1.459 µV post, y el nivel alto más bajo fue 1.799999 V pre y 1.799909 V post. A partir de 2030 ns se repitieron RESET, SET y RESET con HOLD intermedios de 98.8 ns verificados. Tras la condición prohibida se aplicaron nuevos mandos SET y RESET, y se verificó retención de ambos estados recuperados. Los tres casos DC con mando corroboraron la tabla. Secuencia completa (referencia histórica) · Muestras pre (referencia histórica) · Muestras post (referencia histórica) · Resumen funcional (referencia histórica) · DC pre (referencia histórica) · DC post (referencia histórica)

| Medición | Pre-layout | Post-layout RC | Diferencia media |
|---|---:|---:|---:|
| SET → Q↑ (2 eventos) | 425.835–425.839 ps | 532.126–532.188 ps | +106.32 ps (+24.97 %) |
| RESET → Q↓ (3 eventos) | 87.121–87.160 ps | 102.818 ps | +15.67 ps (+17.99 %) |

La transición SET descarga primero Qbar y luego carga Q por los dos PMOS en serie. RESET descarga Q directamente a través del NMOS de entrada. La tabla completa incluye los cruces de Qbar. Los retardos son mediciones nominales sin un máximo establecido por el proyecto. Comparación de retardos (referencia histórica) · [Flanco SET](<../../../../Magic/etapa14_20261124T065355Z_LATCH_SR/20261124T065918Z_principal/retardo_set.svg>) · [Flanco RESET](<../../../../Magic/etapa14_20261124T065355Z_LATCH_SR/20261124T065918Z_principal/retardo_reset.svg>)

### Arranque y liberación simultánea

El banco empezó con S=R=0 y el punto de operación que encontró Ngspice. No se usaron `.ic`, `.nodeset`, UIC, desfase de entradas ni perturbaciones artificiales para seleccionar una salida. En pre ambas salidas empezaron a 0.814575 V y en post a 0.814076/0.814075 V. Antes del primer RESET, las salidas espontáneamente alcanzaron 01 a 3.843 ns en pre y 10 a 5.166 ns en post, según los umbrales de la prueba. El punto DC cercano a la intersección simétrica es un equilibrio inestable de la realimentación positiva. El orden de cálculo, el redondeo y las diferencias físicas de ruteo pueden amplificar un desequilibrio pequeño. En hardware también influirían ruido y desajuste de dispositivos. El arranque se observó sin emplearlo como criterio de aprobación. Detalle del arranque (referencia histórica)

Se impuso S=R=1 de 2360.1 a 2370 ns. Ambas salidas quedaron LOW, con máximo de 27.6 µV en la ventana pre y 27.0 µV en la post. S y R cruzaron 0.90 V en bajada a 2370.05 ns. Tras la liberación, pre alcanzó (Q,Qbar)=(1,0) a 2.006 ns y post alcanzó (0,1) a 1.253 ns, medidos hasta la primera muestra a partir de la cual ambas salidas permanecen válidas en su nuevo estado. En pre las salidas pasaron unos 0.980 ns simultáneamente entre 0.54 y 1.26 V, con diferencia de hasta 10 mV. Post se separó antes de cumplir ese criterio en un tramo medible. La extracción tiene distintas cargas distribuidas: los capacitores a GND en los puertos Q y Qbar son 1.57808 y 1.28279 fF y hay 0.25757 fF de acoplamiento mutuo. Estas asimetrías favorecen una rama en la simulación nominal. Los estados observados y los tiempos de recuperación corresponden a esas corridas, sin garantía de estado final o de tiempo máximo para una liberación física simultánea. Ngspice terminó con retorno 0 en DC y transitorio de ambos modelos, sin aborto, `timestep too small` ni fallo de convergencia. Liberación (referencia histórica) · Resultados pre (referencia histórica) · Resultados post (referencia histórica) · Log Ngspice pre (referencia histórica) · Log Ngspice post (referencia histórica)

## DRC, extracción, LVS y GDSII

Magic ejecutó `drc(full)` sobre toda la envolvente de la NOR2 y del latch jerárquico, con cero violaciones en ambos. La extracción LVS usó el estilo `ngspice()` y `ext2spice lvs` sin parásitos. La extracción para simulación aplanó el latch, conservó puertos e incorporó resistencia distribuida y capacitancias a tierra y de acoplamiento, con umbrales de R y C en cero, y `extresist all`. El netlist post contiene 8 MOS, 44 R y 41 C. El cotejo colapsó la red de resistencias y recuperó las ocho redes eléctricas esperadas, incluidos ambos nodos internos de las series PMOS, sin cortocircuitos entre puertos. Los cuatro cuerpos PMOS llegan a VDD y los cuatro NMOS a GND. DRC (referencia histórica) · [Referencia Xschem](<../../../../Magic/etapa14_20261124T065355Z_LATCH_SR/20261124T065918Z_principal/LATCH_SR.spice>) · Extracción LVS (referencia histórica) · Extracción RC (referencia histórica) · Log RC (referencia histórica) · Cotejo de puertos, cuerpos y MOS (referencia histórica)

Netgen aplicó el setup del PDK y resolvió la simetría de las ramas por los nombres de los puertos. El informe muestra coincidencia única de `NOR2_COMPACT` con sus cuatro MOS y de `LATCH_SR` con dos instancias, seis redes externas y listas de pines equivalentes. El cotejo directo de los netlists confirma también el orden y el sentido R→Q, S→Qbar de las instancias. Informe LVS (referencia histórica) · Log Netgen (referencia histórica)

KLayout 0.30.12 confirmó la celda superior `LATCH_SR`, sus seis etiquetas sobre sus respectivos puertos, dos instancias de `NOR2_COMPACT`, ocho canales MOS y dos taps de cada tipo. Se cotejó la geometría de NOR2 por XOR de regiones en 13 capas/subcapas contra el GDSII histórico verificado. La captura muestra los dos pozos, los rieles comunes y las dos ramas de realimentación. La unidad de base de datos es 0.001 µm. Inventario principal (referencia histórica) · [Captura KLayout](<../../../../Magic/etapa14_20261124T065355Z_LATCH_SR/20261124T065918Z_principal/fisico/LATCH_SR_klayout_aprobado.png>)

| Exportación | SHA-256 | Evidencia |
|---|---|---|
| Principal, entrega definitiva | `8763a803e9075b1723d2e43643caebcc7e2c82a38c43aeba8c6ca6ec248234e4` | GDSII (referencia histórica) · Log KLayout (referencia histórica) |
| Reproducción independiente | `e8f127512980db0cf46fdb02e9810aa603525a05557aab5582f354cd3562c835` | GDSII (referencia histórica) · Log KLayout (referencia histórica) |

La comparación binaria por registros identifica las diferencias exclusivamente en las fechas de `BGNLIB` y `BGNSTR`. Los demás registros, incluida la geometría, jerarquía y textos, son idénticos. Ambos hashes se verificaron con el informe de inspección respectivo. Idénticos también el netlist Xschem, la extracción LVS y las ondas pre. En RC cambió el orden de diez capacitores de acoplamiento con los mismos nodos y valores. Desde el primer RESET, la mayor diferencia entre las ondas post de las dos corridas fue 0.435 nV. Antes de ese pulso, alcanzó 1.796 mV a 5.086 ns durante la resolución del arranque. Cotejo reproducible (referencia histórica) · Inventario independiente (referencia histórica)

## Reproducción y respaldo

Se usaron open_pdks 1.0.607 (`1fa8856ba7699464219b3c76b5345153ae191149`), Xschem 3.4.8RC, Ngspice 47, Magic 8.3.681, Netgen 1.5.323 y KLayout 0.30.12. Todas las corridas usaron `PDK_ROOT=/usr/local/share/pdk` y `PDK=sky130A`. Cada corrida escribe dentro de su carpeta fechada. El banco escribe `ondas.tsv` en el directorio de trabajo y cada análisis se ejecutó en su propia carpeta pre o post. Los originales de NOR2 conservan sus huellas históricas. Se verificó el respaldo inicial de 257 archivos y el complemento del generador de Magic. Manifiesto del respaldo (referencia histórica) · Manifiesto complementario (referencia histórica) · Rutas originales (referencia histórica) · Manifiesto de entrega (referencia histórica)

Desde la carpeta de Etapa 14, ejecutar `bash scripts/reproducir.sh` para crear una corrida desde Xschem hasta la exportación. Ejecutar `bash scripts/klayout.sh RUTA_DE_CORRIDA aprobado` para la inspección en WSL con el visor de Windows y `python3 -B scripts/comparar.py RUTA_DE_CORRIDA` y `python3 -B scripts/graficas.py RUTA_DE_CORRIDA` para regenerar tablas y figuras. `python3 -B scripts/cotejar_reproduccion.py PRINCIPAL REPRODUCCIÓN` compara dos corridas ya inspeccionadas. Traza principal (referencia histórica) · Traza independiente (referencia histórica) · [Códigos de salida](<../../../../../../04_Documentacion/Evidencias/DEC38/reproduccion/codigos.txt>) · Incidencias (referencia histórica)
