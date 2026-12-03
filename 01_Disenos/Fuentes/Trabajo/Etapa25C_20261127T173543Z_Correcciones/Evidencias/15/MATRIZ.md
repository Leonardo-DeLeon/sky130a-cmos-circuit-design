# Actividad 15 · Matriz de cumplimiento SKY130A

Fuente oficial consultada. [Alcance del PDF docente](<../../../../../../04_Documentacion/REQUISITOS_PDF.md>), p. 1, §1 y §2.II, actividad 15. Creación según metadato 2026-11-23 09:20:59 UTC−07:00. SHA-256 `bbdde7a0815a6c6e3df0b8aeac725788554c836102cd0115417d5423d5420fa7`.

| Origen | Entregable y criterio | Evidencia de CMP2 | Estado |
|---|---|---|---|
| PDF p. 1 §2.II y Etapa 12 | Comparador binario unsigned de dos bits con las ecuaciones GT/EQ/LT y prioridad del MSB. Estructura jerárquica reutilizable. | Esquemático CMP2 (referencia histórica) · Esquemático CMP1 (referencia histórica) · Referencia (referencia histórica) | CUMPLIDO |
| PDF p. 1 §1.1 | Esquemáticos, símbolos y banco Xschem con la interfaz de nueve puertos. | CMP2.sym (referencia histórica) · CMP1.sym (referencia histórica) · Banco (referencia histórica) | CUMPLIDO |
| PDF p. 1 §1.2 y Etapa 12 | DC nominal TT, 1.8 V y 27 °C. Las 16 combinaciones producen una única salida HIGH y las tres salidas correctas. | Tabla DC (referencia histórica) · Bancos (referencia histórica) | CUMPLIDO |
| PDF p. 1 §1.2 y Etapa 12 | Transitorio de uno y varios bits, con retardo, glitches y estado asentado de las tres salidas. | [Resultados pre](<../../../../../../04_Documentacion/Evidencias/DEC38/reproduccion/resultados_pre.json>) · [Medidas](<../../../../Magic/etapa12_20261124T060503Z_CMP2/20261124T061021Z_r02/CMP2_pre_medidas.csv>) | CUMPLIDO |
| PDF p. 1 §1.3 y Etapa 12 | Layout Magic jerárquico con nueve puertos, dos CMP1 y copias verificadas de cuatro hojas. | Layout (referencia histórica) · [Control físico](<../../../../Magic/etapa13_20261124T062204Z_CMP4/referencias/control_fisico.json>) | CUMPLIDO |
| PDF p. 1 §1.4 | DRC completo con cero violaciones en el top y sus subceldas. | DRC (referencia histórica) | CUMPLIDO |
| PDF p. 1 §1.5 | Referencia y dos extracciones diferenciadas para LVS y simulación RC. | Referencia (referencia histórica) · LVS (referencia histórica) · RC (referencia histórica) | CUMPLIDO |
| PDF p. 1 §1.6 y Etapa 12 | Simulación de estados y transiciones de las tres salidas post-layout con los mismos estímulos. Comparación de retardos y glitches. | DC post (referencia histórica) · Medidas pre/post (referencia histórica) · Análisis one-hot (referencia histórica) | CUMPLIDO |
| PDF p. 1 §1.7 | LVS integrado con pines, conectividad, dispositivos y propiedades comprobadas. | Informe LVS (referencia histórica) · [Control físico](<../../../../Magic/etapa13_20261124T062204Z_CMP4/referencias/control_fisico.json>) | CUMPLIDO |
| PDF p. 1 §1.8 | GDSII con nueve puertos, celda superior y jerarquía verificadas en KLayout. Identificación por SHA-256. | GDSII (referencia histórica) · Inventario (referencia histórica) · [SHA-256](<../../../../../../04_Documentacion/Evidencias/DEC38/reproduccion/fisico/SHA256_GDS.txt>) | CUMPLIDO |
| AGENTS.md y Etapa 12 | Respaldo SHA-256, originales preservados y evidencia de intentos y correcciones. | Respaldo (referencia histórica) · Entradas (referencia histórica) · Incidencias (referencia histórica) | CUMPLIDO |
| Etapa 12 | Reproducción independiente y comparación de resultados, geometría y jerarquía. | Traza independiente (referencia histórica) · Cotejo (referencia histórica) | CUMPLIDO |
| PDF p. 1 §1.2 | CA cuando corresponda. La función combinacional y sus retardos se verifican mediante DC y transitorio. | Bancos (referencia histórica) | NO APLICABLE |
| AGENTS.md §8 | DRC y LVS sobre GDSII reimportado cuando se exija. El alcance aplica DRC/LVS al layout Magic e inspección a la exportación. | Flujo físico (referencia histórica) | NO APLICABLE |
