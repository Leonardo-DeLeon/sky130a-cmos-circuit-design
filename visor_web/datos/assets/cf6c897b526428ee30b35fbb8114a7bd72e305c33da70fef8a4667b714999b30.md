# Matriz de cumplimiento · Actividad 18, Flip-Flop D

Fuente oficial y alcance aplicable en p. 1, §1 y §2.III. La p. 2 se dedica a circuitos analógicos. [Requisitos verificados](referencias/PDF_actividad18.md)

| Circuito o requisito | Criterio de aceptación | Evidencia | Estado |
|---|---|---|---|
| DFF_MS · Actividad 18, arquitectura | Dos etapas de memoria, fase baja en el maestro y fase alta en el esclavo, conexión QM entre etapas | [Esquemático](diseno/DFF_MS.sch) · [Latch D](diseno/LATCH_D.sch) · [LVS](20261124T164654Z_principal/DFF_MS_lvs.out) | CUMPLIDO |
| DFF_MS · Actividad 18, disparo por flanco | Capturar 0 y 1 solo con CLK↑. D variable durante HIGH y LOW, secuencia repetida, arranque libre, recuperación, retención con CLK↓ y salidas complementarias asentadas | Pre (referencia histórica) · Post (referencia histórica) · [Gráfica](20261124T164654Z_principal/transitorio_pre_post.svg) | CUMPLIDO |
| §1 · 1 Xschem | Extraer la referencia desde el esquema con D, CLK, Q, Qbar, VDD y GND y entregar símbolo | [Símbolo](diseno/DFF_MS.sym) · [Referencia](20261124T164654Z_principal/DFF_MS.spice) · Vista (referencia histórica) | CUMPLIDO |
| §1 · 2 Ngspice | Puntos de operación DC y transitorio pre-layout SKY130A TT, 1.8 V, 27 °C, 10 fF por salida con pruebas válidas de niveles y tiempo | [Banco](diseno/TB_DFF_MS.sch) · Resultados pre (referencia histórica) · DC (referencia histórica) | CUMPLIDO |
| §1 · 3 Magic | Layout integrado con las seis terminales, reloj, lógica de fase, lazos SR, alimentación y cuerpos | [Layout](20261124T164654Z_principal/fisico/DFF_MS.mag) · [Cotejo RC](20261124T164654Z_principal/fisico/conectividad_rc.json) | CUMPLIDO |
| §1 · 4 DRC | Cero violaciones en la celda superior y subceldas con `drc(full)` | [Registro DRC](20261124T164654Z_principal/fisico/drc.log) | CUMPLIDO |
| §1 · 5 Extracción | Referencia Xschem, extracción LVS y extracción RC diferenciadas con mapeo y topología comprobados | [LVS](20261124T164654Z_principal/fisico/DFF_MS_lvs.spice) · [RC](20261124T164654Z_principal/fisico/DFF_MS_RC.spice) · [Log RC](20261124T164654Z_principal/fisico/rc/extraer_rc.log) | CUMPLIDO |
| §1 · 6 Post-layout | Nueve capturas, retención, CLK→Q, setup, hold, pulsos mínimos e internos con el mismo banco de referencia | RC funcional y temporal (referencia histórica) · DC (referencia histórica) | CUMPLIDO |
| §1 · 7 Netgen | Coincidencia única integrada de DFF_MS, seis puertos y ningún error de conectividad o propiedades | [Informe](20261124T164654Z_principal/DFF_MS_lvs.out) | CUMPLIDO |
| §1 · 8 KLayout | GDSII de la revisión, huella, celda superior, jerarquía, capas y seis puertos inspeccionados | [GDSII](20261124T164654Z_principal/fisico/DFF_MS.gds) · [Inventario](20261124T164654Z_principal/fisico/DFF_MS_klayout_principal.json) · [Captura](20261124T164654Z_principal/fisico/DFF_MS_klayout_principal.png) | CUMPLIDO |
| Etapa 15 · Race-through | Medir el solape de la variante directa y someter las habilitaciones finales a pruebas en ambos flancos | Reloj de 100 ps (referencia histórica) · Reloj de 500 ps (referencia histórica) | CUMPLIDO |
| Etapa 15 · Márgenes y comparación | Barrer setup/hold/pulsos HIGH y LOW en ambas direcciones y conservar límites ensayados, eventos y ondas | [Barrido pre](20261124T164654Z_principal/pre/barridos.csv) · [Barrido post](20261124T164654Z_principal/post/barridos.csv) · [Comparación](20261124T164654Z_principal/comparacion_barridos.csv) | CUMPLIDO |
| Etapa 15 · Reproducción y SHA-256 | Corrida independiente completa y cotejo de resultados. Respaldos verificables | [Cotejo](cotejo_reproduccion.json) · Validación (referencia histórica) · [Manifiesto](SHA256SUMS.txt) · Respaldo (referencia histórica) | CUMPLIDO |
| DFF_MS · AC de pequeña señal | El PDF lo aplica cuando corresponde al circuito | Las magnitudes solicitadas son de conmutación transitoria y retención secuencial | NO APLICABLE |
