# Pruebas gráficas de presentación

Dentro del sandbox, X11 devolvió `unable to open display :0` y WSL interop devolvió `UtilBindVsockAnyPort`. Con acceso a la sesión gráfica del mismo equipo respondieron WSLg y Windows interop. Las aperturas usaron la candidata trasladada a una ruta con espacios. 

| Objeto | Evidencia actual |
|---|---|
| Xschem | 14 ventanas nuevas visibles, esquema y banco de 3, 4, 11, 20, 30, 32 y 33. Título cotejado con el archivo. |
| Magic | 7 ventanas visibles con el nombre de la celda. Se verificó la jerarquía de la copia local. |
| KLayout Windows 0.30.12 | 7 ventanas visibles y comprobación del documento por título o árbol de automatización. Apertura del GDSII con `-ne -nc`. |
| Ngspice | RAW de AND2 con 17,104 puntos y visualización de la señal v(z). Se verificaron ventana, vectores y código de salida. |
| SVG, PNG y PDF | Ventanas verificadas para las dos gráficas nuevas de CONTADOR4 y el PDF oficial. Las gráficas archivadas catalogadas se cotejaron por formato y huella. |
| Informes y matrices | 27 fichas con acceso de texto y guía de ocho pasos enlazada. |

[WSLg](Registros/Etapa26/GUI_LINUX.csv) · [KLayout Windows](Registros/Etapa26/GUI_KLAYOUT.csv) · [Ngspice](Registros/Etapa26/GUI_NGSPICE.log) · [SVG, PNG y PDF](Registros/Etapa26/GUI_GRAFICAS_PDF.log) · [API KLayout](Registros/Etapa26/GDS_API.csv)

Se cubrieron las cuatro categorías con aperturas representativas. Las otras 20 actividades tienen accesos verificados y sus aperturas gráficas individuales quedan sin muestrear.

## Repetición manual en WSL2

Desde la raíz extraída, en una terminal fuera del sandbox, activa las herramientas de consulta.

~~~bash
export PDK_ROOT=/usr/local/share/pdk PDK=sky130A
export KLAYOUT_EXE=@WINDOWS_HISTORICO@/AppData/Roaming/KLayout/klayout_app.exe
xdpyinfo >/dev/null
cmd.exe /c ver
./circuitos
~~~

Abre 3 y 4 en la categoría 1, 11 en la 2, 20 en la 3 y 30, 32 y 33 en la 4. Usa opciones 1, 2, 6 y 7. Comprueba el nombre del esquema, banco, celda y GDSII en cada ventana. En la actividad 4, opción 3, elige el RAW y ejecuta `display`, `plot v(z)` y `quit`. Elige una gráfica pre o post. Puedes usar `wslview "ruta de la gráfica"` o abrir la ruta UNC impresa con el navegador de Windows.
