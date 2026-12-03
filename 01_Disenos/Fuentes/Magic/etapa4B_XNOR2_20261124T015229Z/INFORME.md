# Actividad 7 · XNOR2 SKY130A

**COMPLETO.** La revisión entregada cumple 1001 para AB = 00, 01, 10, 11 en
DC y en los estados asentados del transitorio, tanto en esquemático como
post-layout. El PDF, página 1, pide CMOS complementario, simulación y layout.
Se aplica la interpretación de la etapa 4A. Cada etapa usa CMOS estático
complementario. La función completa se implementa con cuatro NAND y un inversor.

## Reutilización y compatibilidad

XNOR2.sch conserva la topología de la fuente. Xschem generó las cinco
instancias jerárquicas. compatibilidad.csv cruza los 18 dispositivos contra
las extracciones de XOR2_NAND e INV, y compatibilidad_integrada.csv repite
la comprobación sobre el XNOR2 extraído. Coincidieron conectividad, modelo,
cuerpo, W, L, nf y mult. Se permiten intercambios D/S del dispositivo
simétrico y se verifican G y B explícitamente. La extracción dibuja un
transistor por instancia, con dimensiones explícitas y sin multiplicaciones.
Los parámetros de geometría de unión AD, AS, PD y PS de Magic se conservaron
en el banco extraído. Estos valores reflejan la geometría física y difieren
de las estimaciones del esquemático para las NAND. No se modificó W ni L.

Se conservaron las geometrías originales en copias. El layout superior las
integra aplanadas. XOR2_NAND conserva su origen y la geometría de INV se
traslada por (128.500, −11.435) µm. Se añadió ruteo en M3 para VDD, GND y
xor_ab, con aterrizajes M1/M2 y vía 2, y contactos a interconexión local
donde corresponde. El punto de conexión de XOR2_NAND.Y llega a INV.input.
La etiqueta xor_ab es interna. Los únicos cinco puertos externos del GDSII
tienen marcador físico, según klayout.log. Se priorizó la reutilización
sobre el área y la longitud del ruteo. Envolvente GDSII de 132.2 × 16.5 µm.

## Simulación y pulsos

SKY130A TT, VDD 1.8 V y 27 °C. El banco de 5 fF reproduce los pulsos
históricos con flancos de 1 ns y 160 ns de duración. El banco de 10 fF
usa estímulos PWL con flancos de 100 ps y estados de 20 ns. En ambas
cargas se barrió A y B de 0 a 1.8 V en pasos de 5 mV con la otra entrada
fija en cada riel. Se evaluaron 32 extremos DC y 38 muestras
transitorias. En los estados estables se aplicó LOW ≤ 0.36 V y HIGH ≥ 1.44 V.
AC no aplica a la verificación lógica de esta actividad.

Los retardos se midieron a 0.9 V para cambios de una entrada a 10 fF.
El máximo tPLH fue 490.79 ps en esquema y
811.82 ps extraído. El máximo tPHL fue
518.33 ps en esquema y 924.35 ps extraído.
Vea retardos.csv para los casos individuales.

El cambio simultáneo 00 → 11 a 10 fF produjo un pulso bajo aun con Y
esperada alta antes y después. La amplitud hacia el riel opuesto se mide
desde 1.8 V. La duración fuera del nivel alto es el intervalo continuo
máximo por debajo de 1.44 V, interpolado entre muestras.

| Modo | Vmín (V) | Vmáx (V) | Excursión hacia bajo (V) | Duración fuera de nivel (ps) |
|---|---:|---:|---:|---:|
| pre | -0.01422 | 1.83239 | 1.81422 | 407.71 |
| post | -0.00609 | 1.81925 | 1.80609 | 677.88 |

glitches.csv contiene todos los cambios simultáneos de ambos bancos,
incluidos extremos, excursión y duración fuera del nivel lógico, y duración
de desviación superior a 1 mV. Se evaluó una ventana desde 0.25 ns antes
hasta 5 ns después del comienzo del flanco. La duración de desviación indica
el tramo continuo máximo. Estos pulsos no se incorporaron a la evaluación
de los estados asentados. Un consumidor que muestree durante una transición
puede observar un valor distinto de la tabla estática.

## Matriz de los ocho pasos del PDF

| Paso | Evidencia de la revisión entregada | Estado |
|---|---|---|
| 1. Xschem | XNOR2.sch, XNOR2.sym, símbolos de NAND e INV, XNOR2_xschem.spice y xschem.log. | Cumplido |
| 2. Ngspice | pre_5fF.spice, pre_10fF.spice, logs, datos y gráficas DC/transitorias. | Cumplido |
| 3. Magic | XNOR2.mag, geometrías fuente y ruteo de integración, con cinco puertos. | Cumplido |
| 4. DRC | magic.log, drc(full), cero violaciones en XNOR2. | Cumplido |
| 5. Extracción | XNOR2.ext, extraido_lvs.spice y parasitos.spice con 45 capacitancias positivas explícitas. Extracción capacitiva, sin R distribuida. | Cumplido |
| 6. Post-layout | Bancos post_5fF y post_10fF, niveles, retardos, ondas y pulsos documentados. | Cumplido |
| 7. LVS | lvs.out con coincidencia única del XNOR2, 18 dispositivos y 13 redes. El cotejo independiente verifica parámetros y cuerpos dispositivo por dispositivo. | Cumplido |
| 8. KLayout | XNOR2.gds, klayout.log y el script de inspección. Celda superior, capas, envolvente y cinco puertos vinculados por SHA-256. | Cumplido |

## Reproducción

Ejecute cada banco con `/usr/local/bin/ngspice -n -b BANCO.spice` desde
una copia aislada. Los bancos incluyen los modelos del PDK en
/usr/local/share/pdk/sky130A. Magic usa `verificar.tcl` con
`sky130A.magicrc`. Netgen compara `extraido_lvs.spice XNOR2` con
`referencia.spice XNOR2` mediante sky130A_setup.tcl. La referencia se obtuvo
activando las directivas del subcircuito superior que Xschem comenta en modo
raíz. Las primitivas del PDK aparecen como cajas negras en Netgen. El cotejo
independiente en compatibilidad_integrada.csv comprueba sus modelos,
dimensiones, multiplicidad y terminales. El comando de KLayout consta en
klayout.log. El primer diagnóstico de KLayout listó también el texto interno
xor_ab. El control final comprobó además los marcadores de puerto.

Respaldo verificado: @RESPALDO_HISTORICO@/etapa4B_XNOR2_20261124T015229Z/MANIFIESTO_SHA256.json.
Los diseños originales y dependencias conservan los hashes del respaldo.
