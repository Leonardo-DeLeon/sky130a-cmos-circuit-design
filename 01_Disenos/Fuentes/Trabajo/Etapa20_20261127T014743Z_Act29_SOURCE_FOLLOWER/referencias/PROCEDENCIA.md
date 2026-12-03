# Procedencia de la Etapa 20

El [Alcance del PDF docente](<../../../../../04_Documentacion/REQUISITOS_PDF.md>) tiene dos páginas y fecha de creación 2026-11-23 09:20:59 UTC−07:00. La [lectura directa de la página 2](PDF_pagina2_lectura.txt) descodificó los mapas ToUnicode y confirmó la fila 29 «Seguidor de fuente» y «Adaptación de impedancias». La [página 1](PDF_pagina1_lectura.txt) fija los ocho pasos. Se conservan también las transcripciones verificadas de la Etapa 19. La huella del PDF es `bbdde7a0815a6c6e3df0b8aeac725788554c836102cd0115417d5423d5420fa7`.

Se buscaron nombres y referencias a seguidores de fuente, source follower y common drain en los repositorios históricos de Xschem, Magic, los analógicos y las prácticas. La ficha previa de la actividad 29 tampoco identificaba una entrega. El núcleo de la Etapa 20 se diseñó con dos NMOS de 1.8 V del PDK.

Se revisó en modo lectura el espejo NMOS 1:1 de la actividad 30. Su subcircuito `espejo_corriente` expone IREF, ID2 y GND, con dos NMOS 4/2 µm y un transistor conectado como diodo. La huella de `espejo_corriente.spice` coincidió con la del catálogo, `9ab02d526ddd1973bb304542edccab01134029860ba85b3d3004252f774ec56c`. Se eligió polarizar de forma independiente un sumidero 4/1 µm para barrer VBIAS y estudiar el margen de M2 con dos MOS integrados. El espejo sirvió como referencia de topología, sin copiar su netlist o layout. Su ruta queda en el catálogo del visor para la actividad 30.

| Referencia | Uso en la Etapa 20 | Evidencia |
|---|---|---|
| Etapa 18, actividad 27 | Funciones de lectura, derivación AC, extracción de armónicos y ejecución de Ngspice, ya conservadas en la Etapa 19 como `medicion_etapa18.py` | [Manifiesto verificado](etapa18_verificacion.log) |
| Etapa 19, actividad 28 | Configuración Xschem, flujos de Magic, GDSII y reimportación adaptados al top; chequeos de conectividad RC adaptados a dos NMOS; trazado comparativo y barridos inspirados en sus scripts | [Manifiesto verificado](etapa19_verificacion.log) |
| SKY130A | `nfet_01v8` de xschem, modelos TT, `sky130A.magicrc`, reglas de Magic, setup de Netgen y capas KLayout | [Huella de entradas](../SHA256_ENTRADAS.txt) · [Modelos TT](SHA256_MODELOS_TT.txt) |
| Herramientas locales | Xschem 3.4.8RC, Ngspice 47, Magic 8.3 r681, Netgen 1.5.323, KLayout 0.30.14 nativo y Matplotlib 3.11.2. Los dos últimos módulos se cargaron de entornos locales existentes | Entorno (referencia histórica) · Comandos (referencia histórica) |

El respaldo previo está en `@RESPALDO_HISTORICO@/Etapa20_20261127T014710Z_Act29`. Su [manifiesto de copia](respaldo_previo.json) conserva 47 rutas originales y huellas verificadas. El comando histórico `compuertas` se coteja con SHA-256 `0b0e56942148b252b3dca0e55f63e39fca03e067c6a0cc116692214b389f7962`. Las huellas de origen se conservan en [SHA256_PROCEDENCIA.txt](SHA256_PROCEDENCIA.txt).
