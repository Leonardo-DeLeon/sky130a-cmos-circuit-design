# Matriz de cumplimiento · Actividad 20

Fuente oficial consultada, `Actividades_diseno_electronico.pdf`, página 1, secciones 1 y 2.III. SHA-256 `bbdde7a0815a6c6e3df0b8aeac725788554c836102cd0115417d5423d5420fa7`. El alcance es un contador síncrono binario de cuatro bits con flip-flops. La página 2 contiene actividades analógicas. [Alcance del PDF docente](<../../../../../../04_Documentacion/REQUISITOS_PDF.md>) · Procedencia (referencia histórica)

| Página y sección | Requisito aplicable | Criterio y evidencia de esta revisión | Estado |
|---|---|---|---|
| 1 · 2.III, actividad 20 | Contador síncrono binario de cuatro bits con flip-flops | Cuatro JK con CLK común, secuencia ascendente módulo 16 y RESET síncrono. Dos vueltas comprobadas en cada modelo. Esquemático (referencia histórica) · Secuencia comparada (referencia histórica) | Cumplido |
| 1 · 1.1 | Captura esquemática y definición de puertos en Xschem | Top y símbolo con ocho pines. Banco Xschem netlistado y ejecutado con carga y condiciones nominales. [Símbolo](<../../../Etapa17_20261126T212356Z_Act20_CONTADOR4/diseno/CONTADOR4.sym>) · Banco (referencia histórica) · [Netlist](<../../../Etapa17_20261126T212356Z_Act20_CONTADOR4/20261126T212356Z_principal/CONTADOR4.spice>) · Corrida del banco Xschem (referencia histórica) | Cumplido |
| 1 · 1.2 | Simulación eléctrica DC y transitoria en Ngspice | Cuatro puntos de polarización, 46 capturas nominales verificadas, arranque sin inicializar, flancos y retención. DC (referencia histórica) · Transitorio (referencia histórica) · Arranque (referencia histórica) | Cumplido |
| 1 · 1.2 | AC cuando corresponda | La función es memoria digital por flanco. DC y transitorio verifican los niveles, la excitación y la temporización requeridos. | No aplicable |
| 1 · 1.3 | Layout en Magic con SKY130A | Top integrado con cuatro JK reutilizados y nueve compuertas auxiliares. Se preservó la geometría de cada celda base por hash y por capa del GDSII. Layout (referencia histórica) · Cotejo de revisión (referencia histórica) | Cumplido |
| 1 · 1.4 | Comprobación DRC | Estilo `drc(full)`, cero violaciones en el top y las ocho subceldas únicas. Registro completo (referencia histórica) | Cumplido |
| 1 · 1.5 | Extracción de elementos y parásitos | Netlist de dispositivos independiente del RC. RC con acoplamiento, resistencia distribuida, ocho puertos, 394 MOS, 201 redes DC y cuerpos conectados. Dispositivos (referencia histórica) · RC (referencia histórica) · Cotejo (referencia histórica) | Cumplido |
| 1 · 1.6 | Evaluación post-layout con parásitos | 46 capturas nominales verificadas en TT, con peores asentamiento 6.939 ns y dispersión de cruces 2.993 ns. Comparación de fases, excitación, realimentación y condiciones de captura. Capturas RC (referencia histórica) · Comparación (referencia histórica) | Cumplido |
| 1 · 1.7 | LVS con Netgen | Setup del PDK, top y ocho puertos equivalentes. Coincidencia única de conectividad y dispositivos. Informe íntegro (referencia histórica) | Cumplido |
| 1 · 1.8 | Visualizar e inspeccionar GDSII con KLayout | Top único, capas, instancias, ocho puertos, 394 canales MOS y 104 taps de cada tipo. Comparación geométrica de cada celda reutilizada. GDSII (referencia histórica) · Inspección (referencia histórica) · [Imagen](<../../../Etapa17_20261126T212356Z_Act20_CONTADOR4/20261126T212356Z_principal/fisico/CONTADOR4_klayout.png>) | Cumplido |

## Criterios adicionales de la Etapa 17

| Criterio | Evidencia y aceptación | Estado |
|---|---|---|
| Inicialización y RESET desde varios estados | Alimentación fija y por rampa, dos capturas registradas, recuperación de polarización indeterminada, RESET desde 0001 y 1001 y liberación en la secuencia nominal. Arranque RC (referencia histórica) · Rampa RC (referencia histórica) | Cumplido |
| Retención y conteo con reloj en marcha o detenido | Dos vueltas, transiciones de acarreo y desbordamiento, retención HIGH/LOW y ausencia de flancos descendentes que alteren el código en nominal. Comprobación (referencia histórica) | Cumplido |
| Temporal integrado | Comparaciones pre/RC, códigos transitorios, skew, ventanas efectivas de setup/hold y separación de fases. Mallas de periodo, anchos HIGH/LOW y apertura de RESET con clasificaciones por punto. Pulsos RC (referencia histórica) · RESET RC (referencia histórica) · Cruces (referencia histórica) | Cumplido |
| Reproducción independiente | Nueva extracción, DRC, LVS, GDSII y KLayout, más repetición eléctrica esencial pre y post. Cotejo (referencia histórica) · Log de reproducción (referencia histórica) | Cumplido |
| Eficiencia, modelos y trazabilidad | TT íntegro verificado por hash, máximo dos procesos con un hilo, sin swaps del proceso nominal RC y cotejo de KLU con SPARSE. Modelos TT (referencia histórica) · Cotejo (referencia histórica) · Incidencias (referencia histórica) | Cumplido |
| Integración en el proyecto | Enlaces al esquema, banco, pre/post, layout, GDSII, DRC, LVS, RC, informe y matriz. Comprobación de `circuitos` y hash de `compuertas`. Pruebas de integración (referencia histórica) | Cumplido |
