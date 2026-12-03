# Actividad 15 · Matriz de cumplimiento SKY130A

Fuente oficial consultada. PDF de actividades (referencia histórica), p. 1, §1 y §2.II, actividad 15. Creación según metadato 2026-11-23 09:20:59 UTC−07:00. SHA-256 `bbdde7a0815a6c6e3df0b8aeac725788554c836102cd0115417d5423d5420fa7`.

| Origen | Entregable y criterio | Evidencia de CMP2 | Estado |
|---|---|---|---|
| PDF p. 1 §2.II y Etapa 12 | Comparador binario unsigned de dos bits con las ecuaciones GT/EQ/LT y prioridad del MSB. Estructura jerárquica reutilizable. | [Esquemático CMP2](diseno/CMP2.sch) · [Esquemático CMP1](diseno/CMP1.sch) · [Referencia](20261124T061021Z_r02/CMP2.spice) | CUMPLIDO |
| PDF p. 1 §1.1 | Esquemáticos, símbolos y banco Xschem con la interfaz de nueve puertos. | [CMP2.sym](diseno/CMP2.sym) · [CMP1.sym](diseno/CMP1.sym) · [Banco](diseno/TB_CMP2.sch) | CUMPLIDO |
| PDF p. 1 §1.2 y Etapa 12 | DC nominal TT, 1.8 V y 27 °C. Las 16 combinaciones producen una única salida HIGH y las tres salidas correctas. | [Tabla DC](20261124T061021Z_r02/pre_dc.csv) · [Bancos](scripts/banco.py) | CUMPLIDO |
| PDF p. 1 §1.2 y Etapa 12 | Transitorio de uno y varios bits, con retardo, glitches y estado asentado de las tres salidas. | Resultados pre (referencia histórica) · [Medidas](20261124T061021Z_r02/CMP2_pre_medidas.csv) | CUMPLIDO |
| PDF p. 1 §1.3 y Etapa 12 | Layout Magic jerárquico con nueve puertos, dos CMP1 y copias verificadas de cuatro hojas. | [Layout](20261124T061021Z_r02/fisico/CMP2.mag) · Control físico (referencia histórica) | CUMPLIDO |
| PDF p. 1 §1.4 | DRC completo con cero violaciones en el top y sus subceldas. | [DRC](20261124T061021Z_r02/fisico/drc.log) | CUMPLIDO |
| PDF p. 1 §1.5 | Referencia y dos extracciones diferenciadas para LVS y simulación RC. | [Referencia](20261124T061021Z_r02/CMP2.spice) · [LVS](20261124T061021Z_r02/fisico/CMP2_lvs.spice) · [RC](20261124T061021Z_r02/CMP2_parasitos.spice) | CUMPLIDO |
| PDF p. 1 §1.6 y Etapa 12 | Simulación de estados y transiciones de las tres salidas post-layout con los mismos estímulos. Comparación de retardos y glitches. | [DC post](20261124T061021Z_r02/post_dc.csv) · [Medidas pre/post](20261124T061021Z_r02/comparacion_medidas.csv) · [Análisis one-hot](20261124T061021Z_r02/comparacion_onehot.csv) | CUMPLIDO |
| PDF p. 1 §1.7 | LVS integrado con pines, conectividad, dispositivos y propiedades comprobadas. | [Informe LVS](20261124T061021Z_r02/CMP2_lvs.out) · Control físico (referencia histórica) | CUMPLIDO |
| PDF p. 1 §1.8 | GDSII con nueve puertos, celda superior y jerarquía verificadas en KLayout. Identificación por SHA-256. | [GDSII](20261124T061021Z_r02/fisico/CMP2.gds) · [Inventario](20261124T061021Z_r02/fisico/CMP2_klayout_aprobado.json) · SHA-256 (referencia histórica) | CUMPLIDO |
| AGENTS.md y Etapa 12 | Respaldo SHA-256, originales preservados y evidencia de intentos y correcciones. | Respaldo (referencia histórica) · [Entradas](SHA256_ENTRADAS.txt) · Incidencias (referencia histórica) | CUMPLIDO |
| Etapa 12 | Reproducción independiente y comparación de resultados, geometría y jerarquía. | Traza independiente (referencia histórica) · [Cotejo](cotejo_reproduccion.json) | CUMPLIDO |
| PDF p. 1 §1.2 | CA cuando corresponda. La función combinacional y sus retardos se verifican mediante DC y transitorio. | [Bancos](scripts/banco.py) | NO APLICABLE |
| AGENTS.md §8 | DRC y LVS sobre GDSII reimportado cuando se exija. El alcance aplica DRC/LVS al layout Magic e inspección a la exportación. | [Flujo físico](scripts/cierre_fisico.sh) | NO APLICABLE |
