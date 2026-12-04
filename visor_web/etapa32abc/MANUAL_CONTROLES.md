# Manual del Layout 3D de SKY130A

Desde la raíz del repositorio en la rama `feature/web-layout-3d`, inicia el servidor HTTP local.

~~~bash
python3 -m http.server 8000 --bind 127.0.0.1 --directory visor_web
~~~

[Abre el inversor de la actividad 01 en Layout 3D](http://127.0.0.1:8000/#01/0/0/layout3d). El servidor entrega archivos estáticos. La pestaña 3D requiere WebGL 2 y ofrece **Abrir Layout 2D** si el navegador no lo puede iniciar. El catálogo, las variantes y el selector de celda GDSII siguen disponibles. El antecedente de una etapa de la actividad 32 muestra su limitación física.

| Acción | Computadora | Móvil |
| --- | --- | --- |
| Girar alrededor del circuito | Arrastra con el botón principal. Con el lienzo enfocado, usa las flechas. | Arrastra con un dedo. |
| Desplazar | Arrastra con Mayús o con el botón secundario. Con el lienzo enfocado, usa Mayús y las flechas. | Arrastra con dos dedos. |
| Ampliar o reducir | Rueda, botones **+** y **−**, o las teclas equivalentes con el lienzo enfocado. | Separa o junta dos dedos, o usa los botones. |
| Ajustar a la ventana | Botón de ajuste o tecla **F** con el lienzo enfocado. | Botón de ajuste. |
| Restablecer el visor | Botón de restablecer o tecla **0** con el lienzo enfocado. | Botón de restablecer. |
| Orientación y proyección | **Isométrica**, **Superior**, **Frontal** y **Lateral**. Alterna **Ortográfica** o **Perspectiva**. | Usa los mismos selectores. |
| Inspeccionar una región | Pulsa la geometría o sitúala en el centro del lienzo y presiona **Intro**. Usa **Esc** para cerrar la selección. | Toca la geometría. |
| Inspeccionar un terminal | Pulsa su rótulo. | Toca su rótulo. |

La vista superior ortográfica coloca +X a la derecha y +Y arriba. La frontal mira desde −Y. La lateral mira desde +X. Los ejes coloreados muestran la orientación actual.

## Capas, separación y corte

- En **Capas SKY130A**, la casilla activa la capa y el deslizador controla su opacidad. **Solo** aísla esa capa. Púlsalo otra vez para volver a mostrar todas. **Restablecer Layout 3D** recupera el conjunto inicial.
- **Terminales verificados** muestra los textos GDSII que el catálogo cotejó con los puertos Magic. Cada rótulo señala un punto XY. Las cajas GDSII de pines y otras anotaciones se dibujan como contornos y comparten el grupo de la capa física.
- **Separación de capas** desplaza los niveles solo en el eje Z. El porcentaje indica el recorrido visual. **Escala Z** multiplica las cotas de visualización entre ×1 y ×4. **Volver a nominal** restablece la separación a 0% y la escala Z a ×1.
- **Plano de corte** recorta la escena por un plano perpendicular a X, Y o Z. Mueve su posición con el deslizador y alterna el lado visible con **Invertir corte**. El borde punteado muestra el plano. La sección queda abierta. Un corte Z con separación o exageración se expresa en porcentaje visual.
- Al pulsar una geometría, **Ver detalle** lleva a su capa, función, ruta de instancia, caja XY original y cotas Z nominales disponibles. Las cajas indican dimensiones de envolvente. La ficha conserva las cotas del modelo nominal al usar la vista explosionada.

Consulta los [criterios de la pila](PILA_TECNOLOGICA.md) y el [informe geométrico](VALIDACION_GEOMETRICA.md).
