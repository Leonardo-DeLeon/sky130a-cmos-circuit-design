# Criterios de cotejo DEC38 fijados antes de ejecutar

- Misma referencia y subcelda PREDEC_AB, interfaces y conexiones. Se admiten rutas y comentarios Xschem distintos. En LVS se exige coincidencia única de ambos tops, sin errores de propiedades, y los mismos conteos del informe r03.
- DRC completo con cero en INV, AND2_COMPACT, PREDEC_AB y DEC38. Geometría GDSII exacta al excluir únicamente las fechas BGNLIB y BGNSTR. La comparación normaliza orientación y orden mediante un cotejo adicional por capa si el orden de registros cambia.
- Se esperan 8 códigos DC y 88 transiciones históricas por fase, con estados finales y polaridad idénticos. Se conservan el banco, carga, temperatura, modelos y umbrales de la receta.
- Cotejo nuevo frente a la misma fase histórica. Tensión DC y máximo ajeno dentro de 1 mV, corriente DC dentro de 1 pA o 1 % relativo, el mayor. Tiempo de asentamiento por transición y ancho máximo de glitches/ventanas dentro de 2 ps o 1 % relativo, el mayor. El conteo por tipo debe coincidir. No se exige identidad de nombres internos ni orden de resistencias y capacitores RC. Se comparan nombres/orden únicamente para diagnosticar diferencias entre los resultados.
