# Actividad 16 · Matriz de cumplimiento SKY130A

PDF oficial (referencia histórica), p. 1, §1 y §2.II, actividad 16. Fecha de creación según metadato 2026-11-23 09:20:59 UTC−07:00. SHA-256 `bbdde7a0815a6c6e3df0b8aeac725788554c836102cd0115417d5423d5420fa7`.

| Origen | Entregable y criterio | Evidencia de CMP4 | Estado |
|---|---|---|---|
| PDF p. 1 §2.II y Etapa 13 | Comparador jerárquico de cuatro bits, con dos CMP2 de la Etapa 12 y prioridad del par alto. | [Esquemático](diseno/CMP4.sch) · [Netlist Xschem](20261124T062634Z_r02/CMP4.spice) · Cotejo de conexiones (referencia histórica) | CUMPLIDO |
| PDF p. 1 §1.1 | Esquemático, símbolo, banco Xschem e interfaz de 13 puertos. | [Símbolo](diseno/CMP4.sym) · [Banco](diseno/TB_CMP4.sch) · [Netlist del banco](20261124T062634Z_r02/TB_CMP4.spice) | CUMPLIDO |
| PDF p. 1 §1.2 y Etapa 13 | 256 estados DC en TT, 1.8 V y 27 °C. Una salida HIGH con distribución 120/16/120 y los seis nodos internos correctos. | [DC pre](20261124T062634Z_r02/pre_dc.csv) · [DC post](20261124T062634Z_r02/post_dc.csv) | CUMPLIDO |
| PDF p. 1 §1.2 y Etapa 13 | Casos transitorios de uno y varios bits, alineados y desfasados, con prioridades y relaciones iguales o cambiantes. | [Bancos](scripts/banco.py) · Resultados pre (referencia histórica) | CUMPLIDO |
| PDF p. 1 §1.3 y Etapa 13 | Layout Magic con 13 puertos, jerarquía de CMP2 y celdas auxiliares preservadas. | [CMP4.mag](20261124T062634Z_r02/fisico/CMP4.mag) · Inventario (referencia histórica) | CUMPLIDO |
| PDF p. 1 §1.4 | DRC completo sin violaciones en el top y las seis definiciones descendientes. | [DRC](20261124T062634Z_r02/fisico/drc.log) | CUMPLIDO |
| PDF p. 1 §1.5 | Referencia y dos extracciones distintas, una para LVS y otra con resistencias distribuidas y capacitancias. | [Referencia](20261124T062634Z_r02/CMP4.spice) · [LVS](20261124T062634Z_r02/fisico/CMP4_lvs.spice) · [RC](20261124T062634Z_r02/CMP4_parasitos.spice) | CUMPLIDO |
| PDF p. 1 §1.6 y Etapa 13 | Comparación pre/post de las salidas y los seis nodos internos, con retardos y pulsos medidos. | [Medidas pre/post](20261124T062634Z_r02/comparacion_medidas.csv) · [Intervalos de salida](20261124T062634Z_r02/comparacion_onehot.csv) · Resultados post (referencia histórica) | CUMPLIDO |
| Etapa 13 · hazards | Repetir el pulso histórico de CMP2 y el vector equivalente en ambos bloques. Medir propagación, amplitudes, cruces, salidas espurias y enmascaramiento. | Referencia CMP2 (referencia histórica) · Transferencia del pulso (referencia histórica) · Señales y cruces (referencia histórica) | CUMPLIDO |
| PDF p. 1 §1.7 y Etapa 13 | LVS del CMP4 integrado, 13 puertos y propiedades de 226 MOS comprobados. | [Informe Netgen](20261124T062634Z_r02/CMP4_lvs.out) · Control físico (referencia histórica) | CUMPLIDO |
| PDF p. 1 §1.8 y Etapa 13 | Inspección de GDSII en KLayout con 13 puertos, jerarquía, capas y 226 canales MOS. | [GDSII definitivo](20261124T062634Z_r02/fisico/CMP4.gds) · KLayout principal (referencia histórica) · KLayout de reproducción (referencia histórica) · [Trazabilidad de ambas huellas](INFORME.md#trazabilidad-de-las-dos-exportaciones-gdsii) | CUMPLIDO |
| AGENTS.md y Etapa 13 | Respaldo y adición de una carpeta nueva, originales preservados y registro de verificaciones e incidencias. | Respaldo (referencia histórica) · [Entradas](SHA256_ENTRADAS.txt) · Incidencias (referencia histórica) | CUMPLIDO |
| Etapa 13 | Corrida independiente y cotejo eléctrico y geométrico. | Traza independiente (referencia histórica) · [Cotejo](cotejo_reproduccion.json) | CUMPLIDO |
| PDF p. 1 §1.2 | CA cuando corresponda. La función combinacional y los retardos se verifican en DC y transitorio. | [Bancos](scripts/banco.py) | NO APLICABLE |
| AGENTS.md §8 | DRC y LVS del GDSII reimportado cuando se exija. El alcance aplica DRC/LVS al layout y la inspección a su exportación. | [Flujo físico](scripts/cierre_fisico.sh) | NO APLICABLE |
