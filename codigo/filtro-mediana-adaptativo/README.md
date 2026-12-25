# Filtro de mediana adaptativo

Elimina ruido «sal y pimienta» (píxeles blancos y negros sueltos) sin perder detalle. Un filtro de mediana normal cambia todos los píxeles; este decide en cada punto si hace falta y con qué tamaño de ventana.

![Comparación](comparacion.png)

## Resultados

PSNR frente a la imagen original; más alto es mejor. Para OpenCV se toma el mejor tamaño de ventana entre 3, 5 y 7.

| Ruido | Sin filtrar | Mejor `medianBlur` | Este filtro | Ventaja |
|---|---|---|---|---|
| 5 % | 17,4 dB | 30,3 dB | 34,4 dB | +4,0 dB |
| 10 % | 14,4 dB | 29,4 dB | 33,5 dB | +4,0 dB |
| 20 % | 11,3 dB | 26,4 dB | 31,3 dB | +4,9 dB |
| 30 % | 9,6 dB | 25,2 dB | 29,3 dB | +4,0 dB |

Medido con una sola fotografía. Con otras imágenes la ventaja cambiará.

## Uso

```bash
python amf.py        # comprobación rápida
python comparar.py   # repite la tabla y la figura
```

```python
from amf import filtro_mediana_adaptativo
limpia = filtro_mediana_adaptativo(imagen_uint8, w_max=7)
```

## Límites

- Solo sirve para ruido de impulsos. Para ruido gaussiano hay métodos mejores.
- Es más lento que OpenCV y usa más memoria, porque guarda cada vecindario completo.
- Un píxel que de verdad es blanco o negro puro puede confundirse con ruido.

Fotografía: Grace Hopper, Marina de los Estados Unidos, dominio público. Viene incluida en Matplotlib.

Referencias: Hwang y Haddad (1995), *Adaptive median filters: new algorithms and results*; Gonzalez y Woods (2018), *Digital Image Processing*.
