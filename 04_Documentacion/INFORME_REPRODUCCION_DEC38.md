# Reproducción independiente de DEC38

Actividad 11. Revisión definitiva 20261124T035624Z_r03, layout fisico_rev02. La búsqueda en las unidades de diseño, respaldos y corte de auditoría encontró la receta histórica y los reintentos de desarrollo. El banco 25B es una verificación eléctrica adicional. La corrida nueva `20261127T192203Z_DEC38_aXMi9e` se ejecutó desde una copia independiente en una ruta con espacios, con perfil de usuario aislado. [Tolerancias previas](Evidencias/TOLERANCIAS_DEC38.md) · [Traza](Evidencias/DEC38/reproduccion/traza.log)

| Comprobación | Resultado |
|---|---|
| Xschem | Netlists DEC38 y PREDEC_AB idénticos salvo comentarios con rutas. Mismos MOS, dimensiones, pines y conectividad. |
| Ngspice | TT, 1.8 V, 27 °C y 10 fF por salida. Pre y post, 8/8 códigos DC, 64/64 salidas DC y 88/88 transiciones con origen y destino asentados. |
| Asentamiento 20–80 % | Máximo 667.327 ps pre y 1853.914 ps post RC. |
| Ventanas transitorias | Ventana zero-hot máxima 286.786 ps pre y 1056.719 ps post. Multi-hot máxima 135.027 ps post. Pulso post de 55.380 ps en Y1 en 000 → 011, con pico de 0.915445 V. |
| Magic | Regla drc(full), cero violaciones en INV, AND2_COMPACT, PREDEC_AB y DEC38. |
| Extracción RC | Resistencia distribuida y capacitancia con umbrales de 0. Los multiconjuntos de pares de nodos y valores coinciden. El orden de los capacitores explica la diferencia de bytes. |
| LVS | Netgen encontró coincidencia única en DEC38 y PREDEC_AB. Las dos extracciones de dispositivos, pines y propiedades coinciden por bytes. |
| GDSII | Los registros de geometría, jerarquía y texto coinciden para ambos tops tras normalizar BGNLIB y BGNSTR. |
| KLayout | API 0.30.14 leyó tops, celdas, capas e instancias y generó PNG. La apertura de Windows desde WSL devolvió UtilBindVsockAnyPort. |

Las 1,764 comprobaciones cumplieron las tolerancias fijadas. Los fenómenos de transición coinciden con r03. [Cotejo](COTEJO_DEC38.csv) · [Resultados completos](Evidencias/DEC38/reproduccion/resultados_pre_post.json) · [Tabla pre](Evidencias/DEC38/reproduccion/pre_tabla_dc.csv) · [Tabla post](Evidencias/DEC38/reproduccion/post_tabla_dc.csv)

[DRC](Evidencias/DEC38/reproduccion/fisico/drc.log) · [LVS DEC38](Evidencias/DEC38/reproduccion/DEC38_lvs.out) · [LVS PREDEC_AB](Evidencias/DEC38/reproduccion/PREDEC_AB_lvs.out) · [KLayout DEC38](Evidencias/DEC38/reproduccion/fisico/DEC38.klayout.json) · [KLayout PREDEC_AB](Evidencias/DEC38/reproduccion/fisico/PREDEC_AB.klayout.json) · [Error WSL](Registros/DEC38_KLAYOUT_WINDOWS.log)

La receta generó layout en el directorio aislado a partir de las fuentes históricas verificadas. Los datos TSV de alta resolución permanecen en la corrida local. El ZIP de revisión lleva tablas y métricas completas, bancos, extracciones, logs, GDSII e inspecciones, más el manifiesto de la corrida íntegra. [Huellas](Evidencias/DEC38/SHA256_CORRIDA_COMPLETA.txt)
