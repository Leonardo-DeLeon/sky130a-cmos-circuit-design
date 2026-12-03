# Matriz de cumplimiento · Actividad 33

Revisión **`20261127T035756447924365Z_principal`**. El PDF oficial (referencia histórica) define el objetivo y los ocho pasos.

| Origen | Requisito | Criterio y resultado | Evidencia | Estado |
| --- | --- | --- | --- | --- |
| p. 2 · IV.33 | Demostrar oscilación | N1 a N5 y OUT alcanzan régimen estable nominal pre y RC. Cuatro arranques documentados. | Etapas (referencia histórica) · Arranque (referencia histórica) | Cumplido |
| p. 2 · IV.33 | Retardos de propagación | Cruces a VDD/2 de cada entrada y salida, tPLH, tPHL y promedio en cinco etapas. | Pre (referencia histórica) · RC (referencia histórica) | Cumplido |
| p. 1 · 1.1 | Esquema y puertos | Jerarquía con cinco etapas y buffer de tres celdas paralelas. Orden VDD/GND/OUT. | Esquema (referencia histórica) · Símbolo (referencia histórica) | Cumplido |
| p. 1 · 1.2 | Ngspice DC y transitorio | VTC de INV y arranque y régimen libre. Bancos Xschem ejecutados en carpeta aislada. AC lineal del oscilador se analiza con modelo alrededor del equilibrio y se verifica con transitorio. | [VTC y FO1](<../../../Etapa23_20261127T033654Z_Act33_RING5/20261127T035756447924365Z_principal/inversor_fo1.svg>) · Bancos (referencia histórica) | Cumplido |
| p. 1 · 1.3 | Layout Magic | Ocho INV verificados, taps, rieles, realimentación, OUT, VDD, GND. | Layout (referencia histórica) | Cumplido |
| p. 1 · 1.4 | DRC completo | Cero violaciones en top, vista plana y ambas vistas reimportadas. | Original (referencia histórica) · GDSII (referencia histórica) | Cumplido |
| p. 1 · 1.5 | Dispositivos y parásitos | Extracciones independientes. Reducción resistiva reproduce ocho redes y 16 MOS con propiedades. | Cotejo RC (referencia histórica) | Cumplido |
| p. 1 · 1.6 | Simulación post-layout | Mismos parámetros de arranque, PVT, carga y umbrales. Verificación de paso, tolerancia y método. | Comparación (referencia histórica) · Convergencia (referencia histórica) | Cumplido |
| p. 1 · 1.7 | LVS Netgen | Coincidencia única, puertos, conexiones de cuerpo y propiedades. Extracción reimportada independiente. | LVS original (referencia histórica) · GDSII (referencia histórica) | Cumplido |
| p. 1 · 1.8 | KLayout y GDSII | Top, jerarquía, capas, 16 canales, 16 taps, puertos, captura y SHA-256. | Inspección (referencia histórica) · Windows (referencia histórica) | Cumplido |
| Etapa 23 | Comparación y variaciones | Anillos 3, 5 y 7 y efecto del buffer, Cext, VDD, proceso y temperatura con límites documentados. | Pre (referencia histórica) · Post (referencia histórica) | Cumplido |
| Etapa 23 | Reproducción y manifiestos | Regeneración nominal y cierre físico dentro de tolerancia. | Cotejo (referencia histórica) · Entrega (referencia histórica) | Cumplido |
| Etapa 23 | Integración en circuitos | Estado canónico, catálogo, índices, artefactos y SHA-256 de compuertas. | Evidencia (referencia histórica) | Cumplido |
