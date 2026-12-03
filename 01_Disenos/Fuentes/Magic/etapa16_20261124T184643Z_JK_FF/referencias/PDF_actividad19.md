# Actividad 19 del PDF oficial

Documento de dos páginas en `@DOCUMENTACION_HISTORICA@/requisitos/Actividades_diseno_electronico.pdf`. Metadatos PDF de creación y modificación 2026-11-23 09:20:59 UTC−07:00. SHA-256 `bbdde7a0815a6c6e3df0b8aeac725788554c836102cd0115417d5423d5420fa7`.

- La p. 1, §2.III, denomina la actividad 19 «Flip-Flop JK» y exige «Estados, excitación y operación secuencial». Se aplica la tabla característica y se deriva la tabla de excitación mediante los pares estado actual/objetivo.
- La p. 1, §1, fija los ocho pasos. Captura y puertos en Xschem, simulación Ngspice, layout Magic/SKY130A, DRC, extracción, simulación post-layout, LVS Netgen e inspección del GDSII en KLayout.
- La p. 2 enumera actividades analógicas 27–33. No aporta requisitos a la actividad 19.

La polaridad del flanco, la estructura DFF maestro-esclavo con realimentación, los siete puertos, la esquina TT, 1.8 V, 27 °C, 10 fF, las pruebas de arranque y temporización y la reproducción independiente corresponden a la Etapa 16. La p. 1 no fija límites temporales numéricos. La simulación transitoria es la prueba aplicable a la memoria y a la excitación del JK. El §1 solicita AC cuando corresponde.
