# Requisitos del PDF oficial

Se leyeron las dos páginas del [Alcance del PDF docente](<../../../../../../04_Documentacion/REQUISITOS_PDF.md>), incluida su capa de texto con mapas ToUnicode. Metadato de creación 2026-11-23 09:20:59 UTC−07:00. El contenido carece de número de edición visible. SHA-256 `bbdde7a0815a6c6e3df0b8aeac725788554c836102cd0115417d5423d5420fa7`.

La página 1, sección 1, exige captura esquemática en Xschem, simulación Ngspice (DC y transitoria, AC según corresponda), layout en Magic/SKY130A, DRC, extracción, simulación post-layout, LVS con Netgen e inspección física con KLayout. La sección 2 de la página 1 clasifica las actividades 1–20. La página 2 contiene la sección IV con 27–33. La numeración oficial tiene un salto entre 20 y 27.

La tabla resume el criterio específico por actividad. Cada ficha del [inventario](<../../../../../../04_Documentacion/INVENTARIO.md>) enlaza las evidencias y el estado canónico. Los [informes y matrices de entrega](<../../../../../../04_Documentacion/INFORMES_Y_MATRICES.md>) contienen criterios medibles y resultados existentes. Los parámetros de prueba que propone cada proyecto se documentan como decisiones de diseño cuando el PDF solo define el alcance.

| Sección y página | N.º | Criterio específico | Estado registrado |
|---|---:|---|---|
| I · 1 | 1 | Inversor PMOS/NMOS con VTC, niveles, layout, DRC y LVS | Completa |
| I · 1 | 2 | NAND2 de cuatro MOS con tabla de verdad, transitorio y flujo físico | Completa |
| I · 1 | 3 | NOR2 CMOS complementaria con tabla, simulación y layout | Completa |
| I · 1 | 4 | AND2 con NAND e inversor y contraste de implementaciones | Completa |
| I · 1 | 5 | OR2 con NOR e inversor, simulación y layout | Completa |
| I · 1 | 6 | XOR2 CMOS a nivel transistor con comparación de topologías, área y retardo | Completa |
| I · 1 | 7 | XNOR2 complementaria con simulación y layout | Completa |
| II · 1 | 8 | Dimensionamiento de MOS de NAND4 | Completa |
| II · 1 | 9 | Dimensionamiento de MOS de NOR4 | Completa |
| II · 1 | 10 | MUX 4:1 jerárquico | Completa |
| II · 1 | 11 | Decodificador 3 a 8 integrado con compuertas | Completa |
| II · 1 | 12 | Medio sumador | Completa |
| II · 1 | 13 | Sumador completo | Completa |
| II · 1 | 14 | Sumador de 4 bits con acarreo en cascada | Completa |
| II · 1 | 15 | Comparador binario de 2 bits | Completa |
| II · 1 | 16 | Comparador jerárquico de 4 bits | Completa |
| III · 1 | 17 | Latch SR con estados y condiciones de operación | Completa |
| III · 1 | 18 | Flip-Flop D maestro-esclavo con disparo por flanco | Completa |
| III · 1 | 19 | Flip-Flop JK con estados, excitación y operación secuencial | Completa |
| III · 1 | 20 | Contador síncrono binario de 4 bits con flip-flops | Cumplido en la Etapa 17 |
| IV · 2 | 27 | Caracterización del inversor en región analógica | Cumplido en la Etapa 18 (referencia histórica) |
| IV · 2 | 28 | Ganancia de voltaje de un amplificador CMOS de fuente común | Cumplido en la Etapa 19 (referencia histórica) |
| IV · 2 | 29 | Adaptación de impedancias con seguidor de fuente | Cumplido en la Etapa 20 (referencia histórica) |
| IV · 2 | 30 | Espejo de corriente y polarización | Completa |
| IV · 2 | 31 | Generación y control de corriente con fuente CMOS | Cumplido en la Etapa 21 (referencia histórica) |
| IV · 2 | 32 | Amplificador operacional CMOS de dos etapas | Cumplido en la Etapa 22 (referencia histórica) |
| IV · 2 | 33 | Oscilación y retardos de propagación en un anillo | Cumplido en la Etapa 23 (referencia histórica) |

El PDF describe la NAND2 como iniciada. El estado canónico registra su cierre posterior. La revisión de la Etapa 22 satisface el alcance de dos etapas de la actividad 32 y conserva el operacional previo como antecedente.
