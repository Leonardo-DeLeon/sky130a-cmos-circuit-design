# Matriz de cumplimiento · Actividad 33

Revisión **`20261127T035756447924365Z_principal`**. El [PDF oficial](referencias/PROCEDENCIA.md) define el objetivo y los ocho pasos.

| Origen | Requisito | Criterio y resultado | Evidencia | Estado |
| --- | --- | --- | --- | --- |
| p. 2 · IV.33 | Demostrar oscilación | N1 a N5 y OUT alcanzan régimen estable nominal pre y RC. Cuatro arranques documentados. | [Etapas](20261127T035756447924365Z_principal/etapas_estacionarias.svg) · [Arranque](20261127T035756447924365Z_principal/arranque_pre_post.svg) | Cumplido |
| p. 2 · IV.33 | Retardos de propagación | Cruces a VDD/2 de cada entrada y salida, tPLH, tPHL y promedio en cinco etapas. | [Pre](20261127T035756447924365Z_principal/pre/C_pos/retardos.csv) · [RC](20261127T035756447924365Z_principal/post/C_pos/retardos.csv) | Cumplido |
| p. 1 · 1.1 | Esquema y puertos | Jerarquía con cinco etapas y buffer de tres celdas paralelas. Orden VDD/GND/OUT. | [Esquema](diseno/RING5.sch) · [Símbolo](diseno/RING5.sym) | Cumplido |
| p. 1 · 1.2 | Ngspice DC y transitorio | VTC de INV y arranque y régimen libre. Bancos Xschem ejecutados en carpeta aislada. AC lineal del oscilador se analiza con modelo alrededor del equilibrio y se verifica con transitorio. | [VTC y FO1](20261127T035756447924365Z_principal/inversor_fo1.svg) · Bancos (referencia histórica) | Cumplido |
| p. 1 · 1.3 | Layout Magic | Ocho INV verificados, taps, rieles, realimentación, OUT, VDD, GND. | [Layout](20261127T035756447924365Z_principal/fisico/RING5.mag) | Cumplido |
| p. 1 · 1.4 | DRC completo | Cero violaciones en top, vista plana y ambas vistas reimportadas. | [Original](20261127T035756447924365Z_principal/fisico/drc.log) · [GDSII](20261127T035756447924365Z_principal/fisico/reimportado/magic.log) | Cumplido |
| p. 1 · 1.5 | Dispositivos y parásitos | Extracciones independientes. Reducción resistiva reproduce ocho redes y 16 MOS con propiedades. | [Cotejo RC](20261127T035756447924365Z_principal/fisico/cotejo_rc.json) | Cumplido |
| p. 1 · 1.6 | Simulación post-layout | Mismos parámetros de arranque, PVT, carga y umbrales. Verificación de paso, tolerancia y método. | [Comparación](20261127T035756447924365Z_principal/comparacion_pre_post.csv) · [Convergencia](20261127T035756447924365Z_principal/convergencia.csv) | Cumplido |
| p. 1 · 1.7 | LVS Netgen | Coincidencia única, puertos, conexiones de cuerpo y propiedades. Extracción reimportada independiente. | [LVS original](20261127T035756447924365Z_principal/fisico/RING5_lvs.out) · [GDSII](20261127T035756447924365Z_principal/fisico/reimportado/RING5_gds_lvs.out) | Cumplido |
| p. 1 · 1.8 | KLayout y GDSII | Top, jerarquía, capas, 16 canales, 16 taps, puertos, captura y SHA-256. | [Inspección](20261127T035756447924365Z_principal/fisico/klayout.json) · [Windows](referencias/klayout_windows.log) | Cumplido |
| Etapa 23 | Comparación y variaciones | Anillos 3, 5 y 7 y efecto del buffer, Cext, VDD, proceso y temperatura con límites documentados. | [Pre](20261127T035756447924365Z_principal/pre/resumen.csv) · [Post](20261127T035756447924365Z_principal/post/resumen.csv) | Cumplido |
| Etapa 23 | Reproducción y manifiestos | Regeneración nominal y cierre físico dentro de tolerancia. | [Cotejo](cotejo_reproduccion.json) · [Entrega](SHA256SUMS.txt) | Cumplido |
| Etapa 23 | Integración en circuitos | Estado canónico, catálogo, índices, artefactos y SHA-256 de compuertas. | Evidencia (referencia histórica) | Cumplido |
