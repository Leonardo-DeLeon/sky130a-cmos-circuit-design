# Pila tecnológica SKY130A

La vista extruye verticalmente las huellas de dibujo del GDSII. El perfil Z es un modelo nominal didáctico. La superficie del silicio corresponde a Z = 0 µm. Se conservaron los límites de las huellas X-Y con su DBU original. Las cotas de fabricación, los perfiles de difusión lateral, la topografía y el dieléctrico completo quedan fuera del modelo.

La [definición JSON](../datos/pila-sky130a.json) registra nombre, layer/datatype, función, color, cotas en µm, espesor, procedencia y supuestos. Sus claves de fuente identifican estos archivos instalados bajo `$PDK_ROOT/sky130A`. Las tres huellas SHA-256 se validan en la prueba geométrica.

| Archivo del PDK | Uso en esta etapa |
| --- | --- |
| `libs.tech/klayout/tech/xsect/sky130.xs` | Modelo base. Proporciona espesores de puerta, alturas de planarización, capas de interconexión y referencias didácticas para regiones de silicio y placas MIM. |
| `libs.tech/klayout/d25/sky130.lyd25` | Referencia de interacción 2.5D. Su operador de intersección distingue LICON sobre polisilicio. Sus espesores forman otro perfil. |
| `libs.tech/magic/sky130A.tech` | Contraste de los tipos de contacto y de las alturas de extracción de Magic. Emplea su propio origen Z y cotas de extracción. |

En el XSection instalado, LI mide 0.10 µm y Metal 1 mide 0.36 µm. La macro D25 usa 0.20 µm y 0.30 µm, respectivamente. Las reglas públicas de SkyWater publican por separado espesores para distintos flujos y usos. Por ejemplo, `Met1Thick` es 0.35 µm para cálculos de antena en S8D. Se tomó toda la sucesión dimensional del modelo XSection instalado para mantener un perfil coherente. [Criterios y supuestos de SkyWater](https://skywater-pdk.readthedocs.io/en/main/rules/assumptions.html) · [Vista 2.5D de KLayout](https://www.klayout.org/downloads/master/doc-qt5/about/25d_view.html)

| Capa | GDSII | Z inicial → final (µm) | Espesor nominal (µm) |
| --- | --- | ---: | ---: |
| Sustrato | Referencia XY | Superficie 0 | Indeterminado |
| Pozo N profundo | 64/18 | −1.20 → 0 | 1.20 didáctico |
| Pozo N | 64/20 | −0.80 → 0 | 0.80 didáctico |
| Difusión y tap | 65/20, 65/44 | −0.12 → 0 | 0.12 didáctico |
| Implantes N+, P+ y corte NPC | 93/44, 94/20, 95/20 | Contornos en Z = 0 | Sin espesor asignado |
| Polisilicio | 66/20 | 0.004 → 0.184 | 0.180 |
| LICON sobre difusión o tap | 66/44 | 0 → 0.940 | 0.940 |
| LICON sobre polisilicio | 66/44 | 0.184 → 0.940 | 0.756 |
| Interconexión local | 67/20 | 0.940 → 1.040 | 0.100 |
| MCON | 67/44 | 1.040 → 1.370 | 0.330 |
| Metal 1 | 68/20 | 1.370 → 1.730 | 0.360 |
| Vía 1 | 68/44 | 1.730 → 2.000 | 0.270 |
| Metal 2 | 69/20 | 2.000 → 2.360 | 0.360 |
| Vía 2 | 69/44 | 2.360 → 2.780 | 0.420 |
| Metal 3 | 70/20 | 2.780 → 3.625 | 0.845 |
| Placa superior MIM sobre M3 | 89/44 | 3.665 → 3.725 | 0.060 |
| Vía 3 sobre metal / sobre MIM | 70/44 | 3.625 / 3.725 → 4.015 | 0.390 / 0.290 |
| Metal 4 | 71/20 | 4.015 → 4.860 | 0.845 |
| Placa superior MIM sobre M4 | 97/44 | 4.900 → 4.960 | 0.060 |
| Vía 4 sobre metal / sobre MIM | 71/44 | 4.860 / 4.960 → 5.365 | 0.505 / 0.405 |
| Metal 5 | 72/20 | 5.365 → 6.625 | 1.260 |

La placa MIM inferior sigue siendo la huella de Metal 3 o Metal 4. En la definición, la placa superior empieza 0.04 µm por encima de la cara superior de ese metal, según `capm_diel_thickness` o `cap2m_diel_thickness`. El operacional de dos etapas contiene la única placa MIM del catálogo y una vía 3 sobre ella. El perfil contempla MIM sobre Metal 4 y pozo N profundo para documentar el proceso. Las geometrías del catálogo carecen de esas dos capas. [Capacitores MIM en la documentación de SkyWater](https://skywater-pdk.readthedocs.io/en/main/rules/device-details.html)

Las máscaras de implante y el corte NPC se representan con contornos, ocultos inicialmente. Un pozo se aproxima por la extrusión de su máscara a la profundidad del modelo. Difusión y tap usan `sd_impl_depth` como referencia didáctica común. La altura visible de polisilicio parte de un óxido nominal de 0.004 µm para el perfil de baja tensión. Los contactos usan el espacio entre niveles de la pila donde está contenida su huella. Para un solape parcial en un GDSII futuro, el visor conserva la huella completa e indica que la cota del contacto es incierta. [Referencias de máscara y GDSII de SkyWater](https://skywater-pdk.readthedocs.io/en/main/rules/layers.html)

El datatype 16 corresponde a geometría de pin. El datatype 5 aporta rótulos y, en algunos GDSII, contornos asociados. Sus cajas se dibujan sin espesor en la cara superior de su capa asociada. Solo los rótulos acreditados aparecen como terminales. El archivo JSON contiene las reglas de asociación para 66–72.
