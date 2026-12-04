# Rendimiento del Layout 3D

Se midió la copia de GitHub Pages bajo un servidor HTTP local, con Microsoft Edge 158.0.4370.45 en Windows y ANGLE D3D11 sobre NVIDIA GeForce RTX 5060 Laptop GPU. La ventana de escritorio fue de 1440 × 1060 px a escala de dispositivo 1. La inspección táctil se hizo en emulación de 390 × 980 px. [Datos de las pruebas](NAVEGADOR_3D.json)

| Top | Hasta la primera llamada de dibujo (ms) | Búferes WebGL (bytes) | VAO | Instancias dibujadas en perfil inicial¹ | Intervalo de cuadro mediano / máximo (ms) |
| --- | ---: | ---: | ---: | ---: | ---: |
| INV | 124 | 2,384 | 14 | 28 | 16.7 / 16.9 |
| NAND2 | 109 | 3,520 | 14 | 56 | 16.7 / 16.9 |
| FULL_ADDER | 118 | 39,472 | 23 | 1,077 | 16.7 / 16.9 |
| CONTADOR4 | 135 | 329,968 | 26 | 8,945 | 16.7 / 16.9 |
| espejo_corriente | 110 | 3,936 | 12 | 84 | 16.7 / 16.9 |
| OPAMP_2STAGE | 111 | 43,920 | 20 | 1,294 | 16.7 / 16.8 |
| RING5 | 111 | 15,520 | 19 | 352 | 16.7 / 16.9 |

¹ Incluye la rejilla y los lotes planos visibles. Ocultar capas en el perfil inicial reduce el recuento respecto de las huellas totales.

La primera métrica abarca la navegación, solicitudes locales, la construcción de escena, la subida de búferes y la primera llamada de dibujo. En las 32 referencias físicas fue de **77–135 ms**, con una mediana de **110 ms**. La prueba interceptó solicitudes, deshabilitó la caché HTTP y consultó el registro del navegador. Mide el entorno de prueba completo.

Los intervalos son 32 muestras de `requestAnimationFrame` durante un giro continuo por teclado. Reflejan la cadencia de la pantalla y se obtuvieron con el reloj del navegador. El contador, con 10,273 huellas, usó 329,968 bytes en los búferes WebGL instrumentados. La cifra contabiliza únicamente los búferes que crea el visor. El rendimiento del móvil físico y el de otros navegadores o controladores queda sin medir.

En las escenas del catálogo un único prisma rectangular se comparte entre las capas. Cada caja aporta una transformación afín XY y dos cotas Z al búfer de instancias. Los polígonos y los PATH reutilizan sus mallas de celda. Cambiar visibilidad, separación o corte usa los mismos búferes. Los cambios de cámara dibujan un cuadro a demanda, con una densidad de píxel limitada a 2. Los módulos y la pila se cargan al entrar en Layout 3D.

Al volver del inversor a Layout 2D se observaron **0 VAO y 0 búferes activos de escena**. Al recorrer todas las vistas y volver al inversor, se recuperó exactamente el tamaño inicial de sus búferes y el número inicial de VAO. Se conserva el contexto y el programa gráfico para reutilizarlos. La prueba comprobó el aviso y el retorno a Layout 2D con WebGL 2 desactivado.

La copia estática entregó el documento de entrada y los otros **616 recursos HTTP** con bytes y MIME comprobados. Se bloquearon las solicitudes fuera del servidor local durante la prueba de navegador. Se aisló una inyección del software de protección del equipo, reproducible también con la regresión histórica. El visor produjo **cero errores HTTP, cero excepciones JavaScript y cero solicitudes externas propias**. La regresión cubrió las fichas 2D, esquemáticos, gráficas, enlaces, historial, licencias y descargas. [Registro 2D](REGRESION_NAVEGADOR.log)

Para repetir con Edge o Chromium ya disponible, abre una pestaña en blanco en un perfil temporal con un puerto local de depuración. Usa la URL del servidor local indicada en la [propuesta de publicación](PROPUESTA_PUBLICACION.md). Los scripts usan Node.js con WebSocket nativo.

~~~bash
node visor_web/scripts/probar_layout3d.mjs "$url" "$run/navegador" "$cdp"
node visor_web/scripts/probar_navegador.mjs "$url" "$run/regresion" "$cdp"
~~~

`url` termina en `/`. `run` es la carpeta de corrida fechada y `cdp` es la URL del puerto de depuración local, por ejemplo `http://127.0.0.1:9387`.
