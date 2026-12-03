# Matriz de cumplimiento · Actividad 18, Flip-Flop D

Fuente oficial y alcance aplicable en p. 1, §1 y §2.III. La p. 2 se dedica a circuitos analógicos. [Requisitos verificados](<../../../../Magic/etapa15_20261124T164531Z_DFF_MS/referencias/PDF_actividad18.md>)

| Circuito o requisito | Criterio de aceptación | Evidencia | Estado |
|---|---|---|---|
| DFF_MS · Actividad 18, arquitectura | Dos etapas de memoria, fase baja en el maestro y fase alta en el esclavo, conexión QM entre etapas | Esquemático (referencia histórica) · Latch D (referencia histórica) · LVS (referencia histórica) | CUMPLIDO |
| DFF_MS · Actividad 18, disparo por flanco | Capturar 0 y 1 solo con CLK↑. D variable durante HIGH y LOW, secuencia repetida, arranque libre, recuperación, retención con CLK↓ y salidas complementarias asentadas | Pre (referencia histórica) · Post (referencia histórica) · Gráfica (referencia histórica) | CUMPLIDO |
| §1 · 1 Xschem | Extraer la referencia desde el esquema con D, CLK, Q, Qbar, VDD y GND y entregar símbolo | Símbolo (referencia histórica) · [Referencia](<../../../../Magic/etapa15_20261124T164531Z_DFF_MS/20261124T164654Z_principal/DFF_MS.spice>) · Vista (referencia histórica) | CUMPLIDO |
| §1 · 2 Ngspice | Puntos de operación DC y transitorio pre-layout SKY130A TT, 1.8 V, 27 °C, 10 fF por salida con pruebas válidas de niveles y tiempo | Banco (referencia histórica) · Resultados pre (referencia histórica) · DC (referencia histórica) | CUMPLIDO |
| §1 · 3 Magic | Layout integrado con las seis terminales, reloj, lógica de fase, lazos SR, alimentación y cuerpos | Layout (referencia histórica) · Cotejo RC (referencia histórica) | CUMPLIDO |
| §1 · 4 DRC | Cero violaciones en la celda superior y subceldas con `drc(full)` | Registro DRC (referencia histórica) | CUMPLIDO |
| §1 · 5 Extracción | Referencia Xschem, extracción LVS y extracción RC diferenciadas con mapeo y topología comprobados | LVS (referencia histórica) · RC (referencia histórica) · Log RC (referencia histórica) | CUMPLIDO |
| §1 · 6 Post-layout | Nueve capturas, retención, CLK→Q, setup, hold, pulsos mínimos e internos con el mismo banco de referencia | RC funcional y temporal (referencia histórica) · DC (referencia histórica) | CUMPLIDO |
| §1 · 7 Netgen | Coincidencia única integrada de DFF_MS, seis puertos y ningún error de conectividad o propiedades | Informe (referencia histórica) | CUMPLIDO |
| §1 · 8 KLayout | GDSII de la revisión, huella, celda superior, jerarquía, capas y seis puertos inspeccionados | GDSII (referencia histórica) · Inventario (referencia histórica) · [Captura](<../../../../Magic/etapa15_20261124T164531Z_DFF_MS/20261124T164654Z_principal/fisico/DFF_MS_klayout_principal.png>) | CUMPLIDO |
| Etapa 15 · Race-through | Medir el solape de la variante directa y someter las habilitaciones finales a pruebas en ambos flancos | Reloj de 100 ps (referencia histórica) · Reloj de 500 ps (referencia histórica) | CUMPLIDO |
| Etapa 15 · Márgenes y comparación | Barrer setup/hold/pulsos HIGH y LOW en ambas direcciones y conservar límites ensayados, eventos y ondas | Barrido pre (referencia histórica) · Barrido post (referencia histórica) · Comparación (referencia histórica) | CUMPLIDO |
| Etapa 15 · Reproducción y SHA-256 | Corrida independiente completa y cotejo de resultados. Respaldos verificables | Cotejo (referencia histórica) · Validación (referencia histórica) · Manifiesto (referencia histórica) · Respaldo (referencia histórica) | CUMPLIDO |
| DFF_MS · AC de pequeña señal | El PDF lo aplica cuando corresponde al circuito | Las magnitudes solicitadas son de conmutación transitoria y retención secuencial | NO APLICABLE |
