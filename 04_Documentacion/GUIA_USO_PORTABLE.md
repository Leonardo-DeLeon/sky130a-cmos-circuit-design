# Uso del visor portátil

En la raíz ejecuta `./circuitos --comprobar`, luego `./circuitos`. Las categorías 1 a 4 contienen los números oficiales 1–20 y 27–33. Cada actividad abre primero su revisión definitiva. La opción 20 presenta variantes didácticas y subceldas. El menú general 6 muestra documentación y accesos históricos.

| Opciones | Acceso |
|---|---|
| 1 | Esquemático Xschem en una copia de consulta. |
| 2 | Banco definitivo con simulación interactiva. Confirma con `REPRODUCIR`. |
| 3 y 4 | Resultados pre y post. Para un RAW lee `display`, grafica con `plot v(señal)` y vuelve con `quit`. |
| 5 | Comparaciones, medidas y caracterización guardadas. |
| 6 y 7 | Layout Magic y GDSII en KLayout. |
| 8–10 | DRC, LVS y extracciones de simulación C o RC y de dispositivos. |
| 11 y 12 | Informe y matriz. |
| 13 | Evidencias en el orden de los ocho pasos del PDF. |
| 15 | Bancos ejecutables y flujos completos adaptados. |
| 18 y 19 | Dependencias, bancos y capturas de inspección de GDSII. |

En la opción 15 selecciona la fase y el banco. Escribe `REPRODUCIR` para comenzar. Ante cualquier otra entrada el visor cancela. Las corridas van a `02_Simulaciones/Corridas` por defecto. Puedes fijar otra carpeta con `SKY130_RUNS`. La matriz de reproducibilidad indica qué evidencia física se conserva y qué flujos se han reproducido en una copia trasladada.
[Demostración](GUIA_DEMOSTRACION_27_ACTIVIDADES.md) · [Reproducibilidad](MATRIZ_REPRODUCIBILIDAD.csv) · [Instalación](GUIA_INSTALACION_SKY130A.md)

## Simulación interactiva en Xschem

En la actividad elige la opción 2 y, si aparece una lista, selecciona un banco.
Tras escribir `REPRODUCIR` se abre una sesión fechada. Pulsa **Netlist** y **Simulate**
en la barra superior. Al generar el netlist del operacional (32), Xschem
pide confirmar la expresión Tcl del símbolo MIM del PDK. Pulsa **Yes** para
continuar con ese banco. Los paneles están bajo el esquemático. El botón **LOAD WAVES**
se acciona con **Ctrl+clic** sobre la flecha. La actualización automática se
verificó con Xschem 3.4.8RC y Ngspice 47.

La terminal imprime la carpeta de sesión. Cada pulsación de Simulate crea
una subcarpeta nueva con el netlist congelado, el RAW y los logs. Los paneles
leen la última corrida correcta de la sesión desde `$netlist_dir/latest`.
Con `SKY130_RUNS` puedes elegir el destino antes de iniciar el visor.

Para abrir un banco directamente con el entorno de la entrega, ejecuta
`python3 06_Visor_Circuitos/interactivo.py --abrir RUTA_AL_BANCO.sch`.
