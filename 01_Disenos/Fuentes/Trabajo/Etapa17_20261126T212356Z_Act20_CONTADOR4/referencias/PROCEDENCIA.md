# Entradas y revisiones reutilizadas

La actividad 20 figura en la página 1, sección 2.III del PDF oficial. El flujo de ocho pasos está en la sección 1 de esa página. La copia consultada tiene SHA-256 `bbdde7a0815a6c6e3df0b8aeac725788554c836102cd0115417d5423d5420fa7`. El PDF prescribe un contador síncrono de cuatro bits construido con flip-flops. El sentido ascendente, el tipo JK, el RESET síncrono y los límites numéricos del banco son decisiones de esta etapa. [Alcance del PDF docente](<../../../../../04_Documentacion/REQUISITOS_PDF.md>) · [Texto extraído](PDF_texto.txt)

| Revisión | Interfaz y uso | Comprobación de origen |
|---|---|---|
| JK_FF, Etapa 16 del 24 de noviembre de 2026, corrida principal 18:48:15 UTC | J, K, CLK, Q, Qbar, VDD, GND. Cuatro instancias de la jerarquía completa, 86 MOS por instancia. | 1,234 entradas SHA-256, más comparación de copias; Q/Qbar con 10 fF en el JK aislado, TT, 1.8 V, 27 °C. El máximo asentamiento histórico de 4.813 ns orientó el periodo inicial de 26 ns. |
| AND2_COMPACT, revisión 2026-10-19, cierre Etapa 1 del 23 de noviembre | A, B, Z, VDD, GND. Cinco instancias superiores, seis MOS cada una. | Manifiesto del cierre y comparación directa de .mag y .sch. |
| OR2, Etapa 3 del 23 de noviembre, 22:32:46 UTC | A, B, Y, VDD, GND. Tres instancias superiores, seis MOS cada una. | Manifiesto del cierre y comparación directa de .mag y .sch. |
| INV / inver, Etapa 2 del 23 de noviembre, 22:27:46 UTC | En Magic, input, out, VDD y GND. Xschem ordena input, VDD, GND y out. Una instancia superior, dos MOS. | Manifiesto del cierre y comparación directa de .mag y .sch. |

Los archivos locales del JK y sus dependencias provienen de su revisión verificada. El registro contiene las ubicaciones originales y las comprobaciones de copia. El GDSII local de referencia permite comprobar las ocho celdas heredadas por capa y por instancia. [Informe del JK](<../../../Magic/etapa16_20261124T184643Z_JK_FF/INFORME.md>) · [Cotejo de reutilización](reutilizacion.log) · [Respaldo](RUTA_RESPALDO.txt)

Ngspice carga `libs.tech/ngspice/sky130.lib.spice` en TT con el PDK instalado. Se verificaron las 170 huellas de los modelos TT registradas en la Etapa 16. [Manifiesto de TT](SHA256_MODELOS_TT.txt) · [Verificación](modelos_tt_verificacion.log)
