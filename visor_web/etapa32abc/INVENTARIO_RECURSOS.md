# Inventario de recursos de la Etapa 32A/B/C

| Recurso de Pages | Archivos | Bytes |
| --- | ---: | ---: |
| Metadatos de Pages | 2 | 88,732 |
| Frontend y licencia | 10 | 127,949 |
| Fichas | 27 | 247,385 |
| Evidencias históricas | 545 | 29,026,969 |
| Catálogo y procedencia | 2 | 115,339 |
| Geometrías JSON | 30 | 522,997 |
| Pila 3D | 1 | 13,266 |
| **Total** | **617** | **30,142,637** |

El [inventario CSV](INVENTARIO_RECURSOS.csv) incluye una huella SHA-256 por recurso de la copia estática. El motor 3D y su pila agregan 56,883 bytes en cuatro recursos cargados bajo demanda. Los 30 JSON geométricos existentes y las 545 evidencias históricas se reutilizan por referencia. El motor WebGL 2 emplea código del repositorio y APIs nativas del navegador. Three.js se evaluó por su soporte de mallas instanciadas, recorte y proyecciones. Se eligió WebGL 2 directo para compartir un prisma entre las formas predominantes y cubrir los controles con una carga local pequeña. La implementación se completó **sin descargar ni instalar dependencias**. [WebGLRenderer de Three.js](https://threejs.org/docs/pages/WebGLRenderer)

## Capturas

- [01 · Inversor en perfil nominal](capturas/01_INV_isometrica.png)
- [02 · Inversor en vista explosionada](capturas/02_INV_explosionada.png)
- [03 · Inversor con plano de corte](capturas/03_INV_corte.png)
- [04 · Contador síncrono de 4 bits](capturas/04_CONTADOR4_isometrica.png)
- [05 · Placa MIM del operacional](capturas/05_OPAMP_placa_MIM.png)
- [06 · Inversor en pantalla móvil emulada](capturas/06_INV_movil.png)
