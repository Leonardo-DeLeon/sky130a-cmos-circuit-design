# Matriz de cumplimiento · Actividad 19

**Actividad 19 COMPLETA.** La ruta y huella del PDF, el respaldo y las condiciones nominales constan en el informe. [Fuente oficial](<../../../../Magic/etapa16_20261124T184643Z_JK_FF/referencias/PDF_actividad19.md>) · [Informe](INFORME.md)

| Fuente y apartado | Requisito y criterio | Estado | Evidencia |
|---|---|---|---|
| PDF p. 1 §2.III, actividad 19 | Ocho filas de estado y excitación verificadas a partir de J, K y el estado previo. | CUMPLIDO | Capturas pre (referencia histórica) · Capturas post (referencia histórica) |
| PDF p. 1 §2.III y encargo §3 | HOLD, RESET, SET y TOGGLE. Q/Qbar cruzan una vez por inversión y no cruzan al retener. Retención durante cambios de J/K en HIGH y LOW y en bajadas. | CUMPLIDO | Secuencia (referencia histórica) · Toggle (referencia histórica) |
| Encargo §§2 y 3 | Estado tomado del esclavo y recuperación sin imponer estado inicial. | CUMPLIDO | [Jerarquía SPICE](<../../../../Magic/etapa16_20261124T184643Z_JK_FF/20261124T184815Z_principal/JK_FF.spice>) · Arranque pre (referencia histórica) · Arranque post (referencia histórica) · SET sostenido (referencia histórica) |
| PDF p. 1 §1 paso 1 | Captura Xschem, símbolo, banco, puertos J K CLK Q Qbar VDD GND. | CUMPLIDO | Esquema (referencia histórica) · Símbolo (referencia histórica) · Banco (referencia histórica) |
| PDF p. 1 §1 paso 2 y encargo §4 | Ngspice pre-layout en TT, 1.8 V, 27 °C, 10 fF por salida, función y medidas temporales del JK. | CUMPLIDO | Banco funcional pre (referencia histórica) · Polarización pre (referencia histórica) · 268 puntos pre (referencia histórica) |
| Encargo §4 | Medir retardo, asentamiento, realimentación, glitches y separación efectiva de fases. | CUMPLIDO | Fases (referencia histórica) · Glitches (referencia histórica) · Capturas (referencia histórica) · Retardos J/K (referencia histórica) · Toggle de 65 ns (referencia histórica) |
| Encargo §4 | Barrer setup/hold de J y K, y pulsos HIGH/LOW para ambas direcciones de captura. | CUMPLIDO | Comparación de límites (referencia histórica) · Barridos pre (referencia histórica) · Barridos post (referencia histórica) |
| PDF p. 1 §1 paso 3 y encargo §5 | Layout jerárquico con DFF_MS, reloj sin solape, realimentación y siete puertos. | CUMPLIDO | Layout (referencia histórica) · Sondas (referencia histórica) |
| PDF p. 1 §1 paso 4 | DRC completo con cero violaciones en la jerarquía. | CUMPLIDO | DRC (referencia histórica) |
| PDF p. 1 §1 paso 5 | Netlists separados para dispositivos, RC y Xschem. Cuerpos y conectividad comprobados. | CUMPLIDO | [Xschem](<../../../../Magic/etapa16_20261124T184643Z_JK_FF/20261124T184815Z_principal/JK_FF.spice>) · Extracción LVS (referencia histórica) · Extracción RC (referencia histórica) · Cotejo RC (referencia histórica) |
| PDF p. 1 §1 paso 6 | Simulación post-layout RC con función y temporización comparables. | CUMPLIDO | Resultados post RC (referencia histórica) · Comparación de ondas (referencia histórica) |
| PDF p. 1 §1 paso 7 y encargo §6 | LVS de JK_FF con setup SKY130A y coincidencia única de siete puertos. | CUMPLIDO | LVS integrado (referencia histórica) |
| PDF p. 1 §1 paso 8 | GDSII de la misma revisión, hash, celda superior, jerarquía y capas comprobadas en KLayout. | CUMPLIDO | GDSII (referencia histórica) · Inventario KLayout (referencia histórica) |
| Encargo §7 | Respaldo fechado legible, comprobación de manifiestos y conservación de celdas verificadas. | CUMPLIDO | Huella original (referencia histórica) · [Manifiestos](<../../../../Magic/etapa16_20261124T184643Z_JK_FF/referencias/manifiestos_dependencias.log>) · Reutilización (referencia histórica) |
| Encargo §§7 y 8 | Reproducción independiente, informe final, medidas/gráficas y manifiesto de entrega verificado. | CUMPLIDO | Cotejo (referencia histórica) · Validación (referencia histórica) · Manifiesto (referencia histórica) · Incidencias (referencia histórica) |
| PDF p. 1 §1 paso 2 | Análisis AC cuando corresponda. | NO APLICABLE | Las métricas de captura, retención y carrera del JK se evalúan con estímulos de gran señal en el tiempo. |
| PDF p. 2 | Actividades analógicas 27–33. | NO APLICABLE | El JK corresponde a la actividad 19 en p. 1. |
