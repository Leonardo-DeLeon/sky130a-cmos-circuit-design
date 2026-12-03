# Actividad 5 · OR2 con NOR2 más inversor

**COMPLETO** para el requisito oficial de OR2. El PDF del profesor, página 1,
exige implementar NOR más inversor, simular y hacer layout. Para AB = 00, 01,
10, 11 la función Y = ¬(¬(A+B)) da 0111. La secuencia 0001 de la solicitud
corresponde a AND2 y se registró como discrepancia.

## Revisión y método

OR2.sch instancia la NOR2 compacta de la actividad 3 y el inversor CMOS de
la actividad 1. Sus copias conservan los hashes de las revisiones de cierre.
OR2.mag integra las geometrías aplanadas, con NOR2 en sus coordenadas
originales e INV desplazado 3.000 µm en X. VDD y GND se conectan en metal 1.
La salida de NOR2 llega a la entrada del inversor mediante un puente en
metal 2. Los seis MOS conservan W/L = 0.42/0.15 µm. Los terminales superiores
son A, B, Y, VDD y GND. Netgen comprobó equivalencia eléctrica tras aplanar
la jerarquía de referencia.

## Condiciones y resultados

Ngspice 47, SKY130A TT, 1.8 V, 27 °C y carga de 10 fF. DC de 0 a 1.8 V por
cada entrada, en pasos de 5 mV, fijando la otra en cada riel. Transitorio
PWL con rampas de 100 ps, intervalos de 20 ns y secuencia 00, 01, 11, 10, 00.
Criterios en los estados estables: LOW ≤ 0.54 V y HIGH ≥ 1.26 V, con límites
exteriores −18 mV y 1.818 V. AC no aplica a esta verificación lógica.
Pasaron los 16 extremos DC y las 10 muestras transitorias. Los retardos
usan cruces de 0.9 V con la otra entrada en cero y son específicos del banco.

| Parámetro | Esquemático | Extraído |
|---|---:|---:|
| VOL_max_V | 3.0560888e-08 | 3.0538359e-08 |
| VOH_min_V | 1.8 | 1.8 |
| tPLH_B_ps | 169.43799 | 178.49165 |
| tPHL_A_ps | 181.70977 | 191.04945 |

## Matriz de los ocho pasos del PDF

| Paso | Evidencia | Estado |
|---|---|---|
| 1. Xschem | OR2.sch, OR2.sym, subceldas copiadas, OR2_xschem.spice y xschem_final.log. | Cumplido |
| 2. Ngspice | pre.spice, pre_final.log, pre_*.tsv, tablas y gráficas DC y transitorias. | Cumplido |
| 3. Magic | OR2.mag, integración de geometrías verificadas y ruteo nuevo. | Cumplido |
| 4. DRC | magic.log, drc(full), DRC_COUNT=0 en OR2. | Cumplido |
| 5. Extracción | OR2.ext, or2_lvs.spice y or2_post.spice, con 14 capacitancias positivas explícitas. | Cumplido |
| 6. Post-layout | post.spice, post_final.log y post_*.tsv; tabla correcta en DC y transitorio. | Cumplido |
| 7. LVS | lvs.out y netgen.log; coincidencia única y sin error de propiedades. | Cumplido |
| 8. GDSII y KLayout | OR2.gds e inspeccionar_gds.rb; klayout.log comprueba celda superior, capas, envolvente y los cinco pines con SHA-256. | Cumplido |

## Reproducción y trazabilidad

El banco SPICE se reproduce desde una copia de la corrida mediante
`/usr/local/bin/ngspice -n -b pre.spice` y `/usr/local/bin/ngspice -n -b post.spice`.
Magic regeneró los netlists y el GDSII con verificar.tcl y sky130A.magicrc.
Netgen comparó `or2_lvs.spice OR2` con `referencia.spice OR2` usando
sky130A_setup.tcl. La referencia se obtuvo activando las directivas del
subcircuito superior que Xschem deja comentadas al netlistar desde la raíz.
El comando de KLayout está en klayout.log.

El primer DRC señaló recintos insuficientes en contactos y ancho de vía 1.
Se corrigió solo el ruteo nuevo de OR2. Xschem detectó terminales sueltos y
la dirección de los pines de alimentación en el símbolo nuevo de NOR2.
Se ajustaron las coordenadas y direcciones de los símbolos locales. Las
copias de esquemáticos y geometrías primitivas conservaron sus hashes.

Respaldo de entradas: @RESPALDO_HISTORICO@/etapa3_OR2_20261123T223246Z/MANIFIESTO_SHA256.json.
MODELOS_TT_SHA256.json identifica los modelos TT cotejados contra el respaldo
verificado de la etapa 2. El PDF usado tiene SHA-256
bbdde7a0815a6c6e3df0b8aeac725788554c836102cd0115417d5423d5420fa7.
