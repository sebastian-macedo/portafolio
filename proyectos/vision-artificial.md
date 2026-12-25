# Visión artificial

## Clasificación de papas nativas del Cusco (2023)

**Proyecto universitario en equipo de dos personas.**

Reconocer 15 variedades de papa nativa a partir de fotos propias, tanto del tubérculo entero como del corte. Partimos de unas 30 fotos por variedad y tipo, mejoramos las imágenes y ampliamos el conjunto con rotaciones y reflejos hasta 14.400 imágenes por tipo.

Exactitud en el conjunto de prueba:

| Modelo | Cortes | Tubérculos |
|---|---|---|
| SVM | 0,99 | 0,99 |
| Faster R-CNN | 0,95 | 0,93 |
| Random Forest | 0,85 | 0,88 |
| CNN propia | 0,83 | 0,91 |

**Límites.** Separamos entrenamiento y prueba después de ampliar las imágenes, así que versiones giradas de una misma foto pueden estar en ambos lados. Las cifras reales con fotos nuevas serían menores. Además, SVM y Random Forest se probaron con 203 imágenes, un conjunto más pequeño que el de las redes. Hoy separaría primero por foto original y ampliaría solo el entrenamiento.

`TensorFlow` `Keras` `PyTorch` `scikit-learn` `OpenCV`

## Filtro de mediana adaptativo desde cero (2026)

**Maestría en Inteligencia Artificial. Trabajo individual.**

Elimina ruido «sal y pimienta» sin emborronar la imagen: la ventana crece solo donde hace falta y solo se cambian los píxeles dañados. Está implementado con NumPy, sin usar el filtro de una librería.

![Original, con ruido, medianBlur de OpenCV y filtro propio](../codigo/filtro-mediana-adaptativo/comparacion.png)

En la prueba reproducible de este repositorio supera al mejor `medianBlur` de OpenCV por 4 a 5 dB con ruido entre 5 % y 30 %. [Ver código y resultados](../codigo/filtro-mediana-adaptativo/).

`NumPy` `OpenCV`

## Clasificación de 18 personajes animados (2026)

**Maestría en Inteligencia Artificial. Trabajo individual.**

Comparación de cinco redes con el mismo reparto de datos: 15.193 imágenes de entrenamiento, 3.799 de validación y 890 de prueba.

| Modelo | Parámetros | Exactitud en prueba | F1 macro |
|---|---|---|---|
| Red densa | 6,46 millones | 0,631 | 0,619 |
| CNN básica | 0,11 millones | 0,821 | 0,819 |
| CNN profunda | 1,25 millones | 0,958 | 0,959 |
| **CNN profunda con aumento de datos** | 1,25 millones | **0,963** | **0,963** |
| Transferencia de aprendizaje | 2,59 millones | 0,433 | 0,429 |

Lo más útil fue el resultado malo: la red preentrenada quedó muy por debajo de una CNN propia más pequeña al trabajar con imágenes de 64 píxeles. La red densa, con muchos más parámetros, también perdió frente a la CNN básica.

El conjunto de imágenes es de terceros y no se incluye.

`Keras` `PyTorch` `scikit-learn` `OpenCV`
