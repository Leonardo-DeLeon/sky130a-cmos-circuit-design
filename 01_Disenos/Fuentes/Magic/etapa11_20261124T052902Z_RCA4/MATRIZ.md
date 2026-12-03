# Actividad 14 · Matriz de cumplimiento SKY130A

Fuente oficial consultada. PDF de actividades (referencia histórica), p. 1, §1 y §2.II, actividad 14. Creación según metadato 2026-11-23 09:20:59 UTC−07:00. SHA-256 `bbdde7a0815a6c6e3df0b8aeac725788554c836102cd0115417d5423d5420fa7`.

| Origen | Entregable y criterio | Evidencia de RCA4 | Estado |
|---|---|---|---|
| PDF p. 1 §2.II y Etapa 11 | Sumador de cuatro bits Ripple Carry Adder con cuatro Full Adder verificados y acarreos FA0 → FA1 → FA2 → FA3. | [Esquemático](diseno/RCA4.sch) · [Referencia jerárquica](20261124T054525Z_r03/RCA4.spice) | CUMPLIDO |
| PDF p. 1 §1.1 y Etapa 11 | Esquemático, símbolo, banco Xschem y 16 puertos. | [Símbolo](diseno/RCA4.sym) · [Banco Xschem](diseno/TB_RCA4.sch) · [Netlist del banco](20261124T054525Z_r03/TB_RCA4.spice) | CUMPLIDO |
| PDF p. 1 §1.2 y Etapa 11 | DC nominal TT, 1.8 V, 27 °C y 10 fF por salida externa. Los 512 casos cumplen la suma de cinco bits y niveles asentados. | [Tabla DC pre](20261124T054525Z_r03/pre_dc.csv) · [Generador de bancos](scripts/banco.py) | CUMPLIDO |
| PDF p. 1 §1.2 y Etapa 11 | Transitorio con generación, propagación, bloqueo, flancos alineados y desfasados, y casos de Cout estable con riesgo de pulso. | [Medidas pre](20261124T054525Z_r03/RCA4_pre_medidas.csv) · Resultados pre/Xschem (referencia histórica) | CUMPLIDO |
| PDF p. 1 §1.3 y Etapa 11 | Layout Magic jerárquico con cuatro copias geométricas verificadas, ruteo y 16 puertos. | [RCA4.mag](20261124T054525Z_r03/fisico/RCA4.mag) · Control físico (referencia histórica) | CUMPLIDO |
| PDF p. 1 §1.4 | Magic `drc(full)` con cero violaciones en el nivel superior y las cinco definiciones descendientes. | [DRC](20261124T054525Z_r03/fisico/drc.log) | CUMPLIDO |
| PDF p. 1 §1.5 y Etapa 11 | Conservar la referencia, la extracción jerárquica para LVS y un netlist distinto con R distribuida, capacitancia y acoplamiento. | [Referencia](20261124T054525Z_r03/RCA4.spice) · [LVS](20261124T054525Z_r03/fisico/RCA4_lvs.spice) · [RC](20261124T054525Z_r03/RCA4_parasitos.spice) · [Configuración RC](scripts/extraer_rc.tcl) | CUMPLIDO |
| PDF p. 1 §1.6 y Etapa 11 | DC completo y transitorio repetidos en RC con estímulos y cargas equivalentes. Registrar niveles, retardos y asentamiento. | [Tabla DC post](20261124T054525Z_r03/post_dc.csv) · [Comparación por señal y caso](20261124T054525Z_r03/comparacion_medidas.csv) | CUMPLIDO |
| Etapa 11 · glitch `111 → 101` | Repetir la referencia histórica, aplicar el evento en FA0, observar C1–C3, Cout y S0–S3 y cuantificar pulsos, amplitudes y cruces de 0.9 V. | Referencia histórica (referencia histórica) · Medidas dirigidas (referencia histórica) · Pulsos dirigidos (referencia histórica) · [Gráfica](20261124T054525Z_r03/RCA4_hazard_FA0.svg) | CUMPLIDO |
| PDF p. 1 §1.7 y Etapa 11 | LVS integrado con setup SKY130A. Verificación de 16 puertos y propiedades de 168 MOS. | [Netgen](20261124T054525Z_r03/RCA4_lvs.out) · Inventario de MOS (referencia histórica) | CUMPLIDO |
| PDF p. 1 §1.8 | Exportar e inspeccionar GDSII en KLayout. Confirmar celda superior, 16 puertos, jerarquía y capas. Registrar su SHA-256. | [GDSII](20261124T054525Z_r03/fisico/RCA4.gds) · [Inventario de KLayout](20261124T054525Z_r03/fisico/RCA4_klayout_aprobado.json) · SHA-256 GDSII (referencia histórica) | CUMPLIDO |
| AGENTS.md y Etapa 11 | Respaldar e identificar entradas por hash. Conservar las celdas originales, las formas de onda y los intentos. | Respaldo (referencia histórica) · [Entradas](SHA256_ENTRADAS.txt) · Incidencias (referencia histórica) | CUMPLIDO |
| Etapa 11 · reproducción | Corrida independiente con cotejo eléctrico, geométrico y jerárquico. Registrar diferencias. | Traza independiente (referencia histórica) · [Cotejo](cotejo_reproduccion.json) | CUMPLIDO |
| PDF p. 1 §1.2 | CA cuando corresponda. La suma combinacional se verifica en DC y transitorio. | [Bancos](scripts/banco.py) | NO APLICABLE |
| AGENTS.md §8 | DRC y LVS sobre GDSII reimportado cuando se exija. El alcance aplica DRC y LVS al layout Magic de origen y la inspección a la exportación GDSII. | [Flujo físico](scripts/cierre_fisico.sh) | NO APLICABLE |
