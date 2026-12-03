# Procedencia y configuración · Actividad 27

## Fuente oficial y respaldo

[Alcance del PDF docente](<../../../../../04_Documentacion/REQUISITOS_PDF.md>), metadato de creación 2026-11-23 09:20:59 UTC−07:00. El documento carece de número de edición visible. SHA-256 `bbdde7a0815a6c6e3df0b8aeac725788554c836102cd0115417d5423d5420fa7`. Se obtuvo el texto de las dos páginas a partir de sus mapas ToUnicode. [Página 1](PDF_pagina1.txt) · [Página 2](PDF_pagina2.txt)

El respaldo fechado de la Etapa 18 conserva 92 archivos comprobados antes de editar, con rutas originales relativas a `/` y huellas SHA-256. También registra el destino anterior de los enlaces de la raíz. Manifiesto del respaldo (referencia histórica) · Enlaces anteriores (referencia histórica)

## Inversor original

Actividad 1, revisión `etapa2_20261123T222746Z_INV`. Se comprobaron 40 entradas de su manifiesto de entrega y 199 copias del respaldo de la Etapa 2. El informe de esa revisión caracteriza lógica y VTC con 10 fF, VDD de 1.8 V, TT y 27 °C. En la unidad definitiva, el árbol de esquemas históricos y los layouts se buscaron bancos de amplificación del INV. Se localizó su banco digital y se creó el banco analógico específico para esta entrega. [Informe original](<../../../Magic/etapa2_20261123T222746Z_INV/INFORME.md>) · [Manifiesto histórico](SHA256_ACT1.txt) · [Verificación actual](verificacion_ACT1.log) · [Manifiesto de respaldo histórico](<../../../../../05_Manifiestos/RespaldosAsociados/etapa2_20261123T222746Z/MANIFIESTO_SHA256.json>)

| Entrada | Procedencia y comprobación |
|---|---|
| `inver.sch` | Copia idéntica del esquemático de cierre de la actividad 1. El netlist regenerado conserva pines y líneas de dispositivos del `referencia.spice` histórico. |
| `inver.sym` | Copia del símbolo usado en la Etapa 17. Orden del esquema y del símbolo `input VDD GND out`. |
| `INV.mag` | Referencia directa al original cerrado. Magic carga una copia de trabajo idéntica en cada corrida. SHA-256 `c8c4ba80e1d32f941a559de8826c6d80051d5a6100824fc4f9252abfb4ec486d`. |
| `INV.gds` | Referencia directa al archivo original y evidencia de identidad en cada corrida. SHA-256 `ac26104add3b0a70f3173914a02dd7b4cbf833caddad868669c9c75850928196`. |
| `parasitos.spice` | Extracción histórica de la actividad 1 con cinco C explícitas. La simulación de la Etapa 18 usa la nueva extracción RC distribuida de la corrida. |
| `INV_RC.spice` | Magic SKY130A a partir de `INV.mag`. Orden `input out VDD GND`. El banco post mapea VIN, VOUT, VDD y 0 en ese orden. SHA-256 `6bde012d92fe2014aa7bff218d2bd40b87bd5ec0e1fac58c72eed8e9f230a6a5`. |

## Herramientas y condiciones

Las corridas exportan `PDK_ROOT=/usr/local/share/pdk` y `PDK=sky130A`. Usan Xschem y sus símbolos SKY130A, Ngspice 47 con `-n` y el `sky130.lib.spice` local en sección TT, Magic 8.3.681 con `sky130A.magicrc` y Netgen con `sky130A_setup.tcl`. KLayout 0.30.12 leyó el GDSII original en modo visor con la definición local `sky130A.lyp`. Las versiones, comandos, archivos de resultados y códigos constan en logs. [Huellas del PDK para TT](SHA256_MODELOS_TT.txt) · Entorno (referencia histórica) · Comandos (referencia histórica) · [KLayout](../20261126T221216Z_principal/fisico/klayout.log)

El bloque analógico usa los modelos de 1.8 V, misma geometría en ambas simulaciones y la misma fuente ideal. La carga histórica de 10 fF sirve como caso nominal del banco. AC compara 10, 50 y 100 fF. Los umbrales de ganancia, saturación y linealidad y el análisis al mismo sesgo se documentan en el [informe](../INFORME.md).
