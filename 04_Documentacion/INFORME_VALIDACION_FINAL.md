# Validación final SKY130A · Etapa 26

**Resultado PARCIAL.** La preparación académica y su presentación en el equipo WSL2 quedan acreditadas. H-16 continúa parcial por la comprobación en otro equipo y la validación integral de las recetas físicas restantes. H-25A-01 permanece abierto con clasificación B.

| Nivel | Estado | Evidencia |
|---|---|---|
| A · Cumplimiento académico | Acreditado | 27 completas, 243 criterios. 209 CUMPLE, 34 CUMPLE CON OBSERVACIONES, 0 EVIDENCIA INSUFICIENTE y 0 NO CUMPLE. |
| B · Presentación y funcionamiento local | Acreditado | 27 fichas y ocho pasos, 70 netlists, demostraciones nominales pre/post de 27 actividades y aperturas de las cuatro categorías. |
| C · Otros entornos compatibles | Parcial | Ruta con espacios y perfil privado. Los árboles originales se ocultaron durante las corridas. Los entornos Python se recrearon offline. Queda pendiente otro equipo y la cobertura de recetas físicas. |

La matriz portátil cubre esquema, símbolo, banco, resultado pre y post, jerarquía Magic, DRC, extracción, LVS, GDSII, informe y matriz por revisión. Se incorporaron 47 subceldas de las revisiones oficiales por identidad SHA-256. Los 29 layouts definitivos cargaron sus celdas locales. DRC, LVS y caracterizaciones extensas conservan su evidencia de revisión. [Matriz portátil](MATRIZ_VALIDACION_PORTABLE.csv)

Se verificaron los 46 bancos Xschem del inventario 25D. El catálogo contiene 64 referencias de menú a 60 rutas únicas, con 38 bancos definitivos. Los 199 bancos SPICE iniciales resolvieron sus entradas. Se añadieron cuatro copias abreviadas para JK y contador. El visor produce RAW para bancos con análisis declarado directamente, como RING5.

El cotejo Xschem conservó sentencias, dispositivos, parámetros, interfaces y conectividad al omitir comentarios, espacios, rutas del encabezado y cierre `.end`. El orden de puertos del netlist directo de INV y NAND2 difiere del de referencia; el banco usa el orden del símbolo y VDD global del esquema. Se verificaron la identidad de los subcircuitos instanciados y los resultados 10 y 1110. Se cotejaron XOR2 y CMP1 por contenido de subcircuito. [Cotejo](Registros/Etapa26/NETLISTS.csv)

Entre las condiciones nominales, DEC38 usa TT, 1.8 V, 27 °C y 10 fF por salida. JK y CONTADOR4 se cotejaron en TT, 1.8 V y 27 °C. El espejo 1:1 se comparó a 20 µA. RING5 obtuvo 3.078926580 GHz pre y 1.477865239 GHz post RC a 1.8 V, igual que los RAW históricos a la precisión indicada. El caso de estrés permanece documentado. [Demostración](GUIA_DEMOSTRACION_27_ACTIVIDADES.md) · [Limitaciones](LIMITACIONES_TECNICAS.md)

**Reproducción.** Clase A para DEC38 y SOURCE_FOLLOWER por sus reproducciones integrales trasladadas en 25D. Clase B para las otras 25 actividades por simulación eléctrica trasladada y evidencias físicas históricas. En 31–33 la receta física adaptada conserva verificación parcial. En las demás actividades B, las recetas físicas archivadas requieren adaptar sus entradas, rutas y salidas. [Matriz de reproducibilidad](MATRIZ_REPRODUCIBILIDAD.csv)

**Hallazgos.** H-13 cerró por recuperación exacta y cotejo de las dos revisiones. El respaldo parcial conserva la diferencia textual original. El balance es de 17 hallazgos cerrados, H-16 parcial y H-25A-01 abierto B. [Cierre](CIERRE_HALLAZGOS_FINAL.csv) · [H-13](INFORME_H13_DISCREPANCIA_HISTORICA.md) · [Cumplimiento](MATRIZ_CUMPLIMIENTO_FINAL.csv)
