# Validación geométrica de la Etapa 32A/B/C

Se cotejó la salida geométrica del motor 3D directamente con los GDSII originales, usando KLayout 0.30.14. El PDF local de `04_Documentacion` se identificó por SHA-256 `bbdde7a0815a6c6e3df0b8aeac725788554c836102cd0115417d5423d5420fa7`. Se aplicó su alcance de inspección física y los criterios de las revisiones registradas. [Resumen académico](../../04_Documentacion/REQUISITOS_PDF.md)

- **30 GDSII únicos**, **32 referencias físicas** en **27 actividades** y **31 fichas de variante**. INV se comparte entre las actividades 01 y 27. PREDEC_AB aparece en el selector del decodificador y en su propia ficha de subcelda. La variante didáctica de operacional de una etapa informa la ausencia de un GDSII acreditado.
- **37,516 formas instanciadas**, **350 colocaciones contando un top por GDSII** y **0 DBU² de XOR en todas las capas**. Coincidieron los multiconjuntos de huellas, sus cajas originales, los top, la DBU y las colocaciones jerárquicas. La auditoría del catálogo base verificó también los textos GDSII, las transformaciones y los 545 recursos históricos.
- **196 terminales en total** al sumar los 30 GDSII únicos. La verificación original coteja nombre, posición y capa de los textos GDSII con puertos Magic. La vista conserva esos puntos.
- Los contactos se comprobaron contra las uniones de huellas inferiores con KLayout. Hay **3,738 LICON** sobre difusión o tap y **868** sobre polisilicio. En el operacional aparece **una vía 3 sobre la placa MIM**, con cota inferior distinta de la vía 3 sobre Metal 3. El cotejo geométrico de este catálogo encontró contactos completamente contenidos o exteriores.
- La prueba sintética cubrió contornos cóncavos, agujeros explícitos y un agujero codificado con puente de ancho cero. También cubrió una matriz de instancias con reflexión y magnificación, una rotación de 45°, la orientación superior X/Y, el rayo en ambas proyecciones y la inspección con cortes y exageración. Los 30 GDSII del catálogo contienen formas de dibujo rectangulares serializadas como cajas.
- El cotejo de pila comprobó el SHA-256 de los tres archivos locales del PDK y la derivación de cada cota desde el XSection instalado. Al dibujar, un búfer de rectángulo se reutiliza con atributos de instancia. Se comprobó la huella XY en DBU y la conversión a coordenadas `Float32` con desviación inferior a 0.05 DBU en los atributos de las instancias.

## Secuencia de validación

| Act. | GDSII | Celdas | Colocaciones con top | Formas | Terminales |
| --- | --- | ---: | ---: | ---: | ---: |
| 01 | INV | 1 | 1 | 36 | 4 |
| 02 | NAND2 | 1 | 1 | 64 | 5 |
| 13 | FULL_ADDER | 5 | 8 | 1,204 | 7 |
| 20 | CONTADOR4 | 9 | 122 | 10,273 | 8 |
| 30 | espejo_corriente | 1 | 1 | 89 | 3 |
| 32 | OPAMP_2STAGE | 1 | 1 | 1,331 | 6 |
| 33 | RING5 | 2 | 9 | 451 | 3 |

Los [resultados por GDSII](COTEJO_3D.csv) y el [cotejo del catálogo y sus fuentes](COTEJO_GDS.csv) cubren los demás circuitos.

## Evaluación de indicios PMOS y NMOS

Se contó la intersección `poly ∩ diff` dentro de `nwell ∩ PSDM` para candidatos PMOS, y fuera de `nwell` dentro de NSDM para candidatos NMOS. En los siete circuitos prioritarios coincidieron los siguientes recuentos PMOS/NMOS con los dispositivos de la extracción histórica. Para INV y NAND2 se usó el informe LVS, y para las topologías jerárquicas se contaron los subcircuitos instanciados.

| Top | Huellas candidatas PMOS / NMOS | Evidencia de extracción histórica |
| --- | ---: | --- |
| INV | 1 / 1 | `etapa2_20261123T222746Z_INV/historico_work/lvs.out` |
| NAND2 | 2 / 2 | `etapa2_20261123T222746Z_NAND2/historico_work/lvs.out` |
| FULL_ADDER | 21 / 21 | `etapa10_20261124T043549Z_FULL_ADDER/20261124T043549Z_r01/fisico/FULL_ADDER_lvs.spice` |
| CONTADOR4 | 197 / 197 | `Etapa17_20261126T212356Z_Act20_CONTADOR4/20261126T212356Z_principal/fisico/CONTADOR4_lvs.spice` |
| espejo_corriente | 0 / 2 | `Espejo_Windows/espejo_corriente_extraido.spice` |
| OPAMP_2STAGE | 5 / 7 | `Etapa22_20261127T030801Z_Act32_OPAMP_2STAGE/20261127T032118198076986Z_principal/fisico/OPAMP_2STAGE_lvs.spice` |
| RING5 | 8 / 8 | `Etapa23_20261127T033654Z_Act33_RING5/20261127T035756447924365Z_principal/fisico/RING5_lvs.spice` |

La coincidencia numérica establece un indicio geométrico. Identificar cada transistor en el visor requeriría cotejar coordenadas y dispositivos individuales con las extracciones de cada revisión, incluidas las variantes LVS de dedos en paralelo. La selección muestra capa, huella y función. La conectividad y los dispositivos acreditados se consultan en los informes de **Procedencia**.

## Reproducción del cotejo

Usa Node.js y el intérprete con KLayout Python 0.30.14 de la [guía de instalación](../../04_Documentacion/GUIA_INSTALACION_SKY130A.md). El proceso lee los GDSII y el PDK configurado en `PDK_ROOT` y `PDK=sky130A`. Escribe las salidas en una corrida fechada.

~~~bash
run="02_Simulaciones/Corridas/Etapa32ABC_$(date -u +%Y%m%dT%H%M%SZ)"
mkdir -p "$run"
node visor_web/scripts/validar_geometria3d.mjs > "$run/HUELLAS_3D.json"
"$SKY130_KLAYOUT_PYTHON" -B visor_web/scripts/cotejar_huellas3d.py "$run/HUELLAS_3D.json" "$run/COTEJO_3D.csv"
"$SKY130_KLAYOUT_PYTHON" -B visor_web/scripts/validar_apartado_fisico.py --csv "$run/COTEJO_GDS.csv"
~~~
