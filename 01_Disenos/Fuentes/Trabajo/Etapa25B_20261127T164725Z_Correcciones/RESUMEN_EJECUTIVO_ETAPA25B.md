# Resumen ejecutivo · Etapa 25B

**COMPLETA.** Las ocho actividades tienen bancos Xschem definitivos editables, comprobados con Ngspice e integrados en `circuitos`. Abrieron los ocho desde la opción 2 del visor con WSLg. Las simulaciones de consulta leen los datos guardados. La reproducción requiere escribir `REPRODUCIR`.

| Actividad | DUT | Función validada |
|---:|---|---|
| 3 | NOR2 compacta | 4 combinaciones, 17 ventanas aprobadas |
| 4 | AND2 compacta | 4 combinaciones, 17 ventanas aprobadas |
| 5 | OR2 | 4 combinaciones, 5 ventanas aprobadas |
| 7 | XNOR2 | 4 combinaciones, 11 ventanas aprobadas a 10 fF |
| 8 | NAND4 | 16 combinaciones, 25 ventanas aprobadas |
| 9 | NOR4 | 16 combinaciones, 25 ventanas aprobadas |
| 10 | MUX4 | 64 combinaciones DC y 81 ventanas transitorias aprobadas |
| 11 | DEC38 | 8 códigos DC, 8 salidas por código y 88 transiciones con origen y destino aprobados |

**H-04 y H-05 cerrados.** Se conservan los cierres anteriores H-01, H-02, H-03, H-15 y el cierre de cobertura H-09. Las ventanas fuera de one-hot de DEC38 y el pulso de XNOR2 se registraron aparte de los estados asentados. [Resultados](INFORME_CORRECCIONES_ETAPA25B.md) · [Seguimiento](CIERRE_HALLAZGOS.csv)

**H-25A-01 permanece abierto, clasificación B.** Los datos de 25A sustentan la excursión nominal de polaridad y el exceso de magnitud pre-layout a 1.85 V. La documentación pública permite identificar los intervalos de validez de SPICE. La exactitud en régimen inverso y la consecuencia física permanecen indeterminadas. RING5 conserva el resultado académico de oscilación y retardos. [Evaluación](INFORME_EVALUACION_RING5.md)

**243 criterios** con 209 CUMPLE, 34 CUMPLE CON OBSERVACIONES, 0 EVIDENCIA INSUFICIENTE y 0 NO CUMPLE. Las ocho regularizaciones corresponden al paso 1 del PDF. Las 27 actividades conservan su estado oficial COMPLETA. Los 1,238 archivos del registro de preservación conservan su SHA-256, incluido `compuertas`. [Matriz](MATRIZ_CUMPLIMIENTO_ACTUALIZADA.csv) · [Comprobaciones](REGISTRO_PRUEBAS.md)
