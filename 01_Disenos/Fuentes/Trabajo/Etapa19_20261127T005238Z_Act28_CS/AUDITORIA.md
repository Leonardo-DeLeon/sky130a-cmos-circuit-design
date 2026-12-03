# Auditoría de los amplificadores históricos · Actividad 28

El [Alcance del PDF docente](<../../../../04_Documentacion/REQUISITOS_PDF.md>), página 2, sección IV, asigna la actividad 28 a **«Amplificador CMOS de fuente común»** con el objetivo **«Ganancia de voltaje»**. La página 1 exige el flujo de ocho pasos. El texto cotejado y el SHA-256 del PDF se conservan en la unidad. [Página 1](referencias/PDF_pagina1.txt) · [Página 2](referencias/PDF_pagina2.txt) · [Procedencia](referencias/PROCEDENCIA.md)

## Hallazgos de las dos variantes

| Elemento | CS_AMP | CS_TRIODE_LOAD |
|---|---|---|
| Arquitectura | NMOS de fuente común y RD ideal de 20 kΩ entre VDD y VOUT. | Mismo NMOS y carga PMOS de puerta fija e independiente. |
| Modelos y dimensiones históricas | `sky130_fd_pr__nfet_01v8`, 10/1 µm. | M1 igual a CS_AMP. M2 `sky130_fd_pr__pfet_01v8`, 2.348/1 µm. |
| Multiplicidad y cuerpos | Un dedo, `nf=1`, `mult=1`, `m=1` efectivo. D a VOUT, G a VIN, S y B a 0. | M1 igual. M2 con D a VOUT, G a VLOAD, S y B a VDD. `nf=1`, `mult=1`, `m=1` efectivo. |
| Fuentes y carga de prueba | VDD 1.8 V, VIN DC 0.754788 V, seno de 1 mV y 1 kHz, AC 1 y CL de 1 pF. | Mismo VDD, VIN DC y CL. VLOAD = 0 V, seno de 0.1 mV a 1 kHz en el resultado final y de 1 mV en el ensayo previo. |
| Resultado registrado | VOUT 0.900004 V, 45.000 µA, −8.866 V/V, 8.31 MHz y THD de 0.111 % a 1 mV. | VOUT 1.200199 V, 45.723 µA, −17.975 V/V y 4.14 MHz. THD de 0.267 % a 0.1 mV y 2.688 % a 1 mV. |
| Región registrada | M1 tenía `Vds−Vdsat ≈ +0.732 V`. | M1 tenía `Vds−Vdsat ≈ +1.033 V` y M2 `Vsd−Vdsat ≈ −0.108 V` en ese punto. |
| Archivos y límites | Esquemático plano, banco, netlists, acta de OP, formas de onda, gráficas e informe. Sin símbolo de subcircuito, extracción física o layout comprobado. | Misma situación. Los datos históricos clasificaban el PMOS en el punto de reposo. |

El catálogo anterior registraba ambas entradas como avances pre-layout. Sus esquemáticos y bancos, netlists, explicaciones y resúmenes nominales coinciden byte a byte con los de la copia Windows del paquete histórico consultado. La búsqueda por nombres de circuito y variantes en los árboles de Magic, Xschem, proyectos y entregas históricas no localizó un layout o GDSII correspondiente a estos dos circuitos. Se cotejaron además los archivos `transistores.csv`, `operating_mos.txt` y `operating_nodes.txt` con la topología y las condiciones indicadas en los bancos. CS_AMP histórico (referencia histórica) · CS_TRIODE_LOAD histórico (referencia histórica) · [Huellas originales](referencias/SHA256_HISTORICOS.txt)

## Decisión de implementación

La carga PMOS de `CS_TRIODE_LOAD` permite integrar la etapa CMOS con sus dos transistores y clasificar el régimen del dispositivo de carga durante la excursión. Se eligió como revisión oficial. La variante didáctica `CS_AMP` verifica físicamente el mismo núcleo NMOS y usa los 20 kΩ ideales en el banco, de modo que permite evaluar la diferencia entre una carga lineal externa y la carga MOS integrada. El objetivo de ganancia admite esa comparación con dos topologías. Los resultados de CS_AMP describen el núcleo con esa carga ideal externa.

Se separaron DUT y banco en las copias nuevas. Los bancos históricos duplicaban los transistores del esquema e incluían `cd` absoluto a la carpeta original y salidas que podían reescribir archivos históricos. Los bancos nuevos instancian los símbolos del DUT y permiten DC, AC y transitorio sin rutas de salida al árbol histórico. Se conservaron modelos, conexiones D/G/S/B y geometría del NMOS. El PMOS pasó de 2.348 a 2.350 µm de ancho para ajustarse a los 5 nm de la cuadrícula, con un incremento de 2 nm (+0.085 %). Se conservaron el largo de 1 µm, un dedo y multiplicidad unitaria. En el esquema pre-layout se actualizaron las estimaciones de difusión del PMOS por ese redondeo. Magic proporciona los valores físicos de área y perímetro para el modelo post-layout.

El sesgo histórico queda documentado como antecedente. El punto de operación actual se derivó de intervalos de excursión con márgenes de saturación, triodo y rieles, y se cotejó mediante OP, DC, AC y transitorio. La carga capacitiva de 1 pF del histórico se sustituyó en el nuevo banco por 10 fF nominales y un barrido de 50 y 100 fF. Los resultados históricos se comparan como referencia de topología bajo sus propias condiciones. [Informe y decisiones de polarización](INFORME.md)
