# Aprendizaje automático y lenguaje natural

## Riesgo de endeudamiento (2025)

**Proyecto final de curso, Smart Data. Trabajo individual.**

Predecir si una persona tendrá problemas de pago en los dos años siguientes. Solo el 5,4 % de los 22.665 casos de prueba son positivos, así que la exactitud engaña y comparé los modelos con otras medidas:

| Modelo | AUC-ROC | AUC-PR | Sensibilidad | Precisión |
|---|---|---|---|---|
| SVM calibrado | 0,734 | 0,112 | 0,647 | 0,116 |
| Random Forest | 0,736 | 0,114 | 0,502 | 0,118 |
| Red neuronal | **0,738** | **0,133** | 0,610 | 0,113 |

Los tres empatan en la práctica. Con una precisión cercana al 12 %, servirían para ordenar casos que una persona revisa, no para rechazar solicitudes de forma automática.

`scikit-learn` `imbalanced-learn` `pandas`

## Anomalías en cardiotocografías (2026)

**Maestría en Inteligencia Artificial. Trabajo individual.** Datos públicos de UCI: 2.126 exámenes y 21 variables.

- **Anomalías:** Isolation Forest marcó 186 registros (8,7 %) y LOF, 41 (1,9 %). Coincidieron en 22.
- **Agrupamiento:** comparé cuatro algoritmos con la clasificación clínica.

| Modelo | Silueta | ARI |
|---|---|---|
| K-Means | 0,169 | 0,119 |
| Mezcla gaussiana | 0,181 | 0,072 |
| Jerárquico (Ward) | 0,107 | 0,003 |
| HDBSCAN | 0,392 | 0,177 |

Ningún agrupamiento reproduce el diagnóstico médico: los valores de ARI son bajos en todos. Las medidas internas por sí solas habrían dado una impresión mejor.

`scikit-learn` `SciPy` `Seaborn`

## Clasificación de textos en español (2025)

Curso de procesamiento de lenguaje natural. 400 textos de cuatro géneros (cuento, fábula, poesía y noticia), 100 por género. Prueba con 60 textos:

| Representación | Modelo | Exactitud |
|---|---|---|
| TF-IDF | Random Forest | 0,883 |
| TF-IDF | Regresión logística | 0,883 |
| TF-IDF | SVM | 0,867 |
| Embeddings | SVM | 0,833 |
| GloVe | Red neuronal | 0,817 |

Con tan pocos textos, los métodos clásicos igualaron o superaron a las redes. Cada texto de prueba vale 1,7 puntos, así que las diferencias pequeñas no son concluyentes.

`spaCy` `scikit-learn` `TensorFlow`

## Etiquetado gramatical con HMM y Viterbi (2026)

**Maestría en Inteligencia Artificial. Trabajo individual.** Etiquetador de categorías gramaticales con un modelo oculto de Márkov de bigramas y el algoritmo de Viterbi, escrito sin librerías de lenguaje. El corpus es pequeño: 173 oraciones y 134 etiquetas, y el 28,2 % de las palabras de validación no aparecen en el entrenamiento.

Por eso el modelo básico acierta solo el 7,8 % en validación cruzada de 10 pliegues. Al añadir suavizado sube al **73,2 %**. El núcleo está compilado con Cython y da los mismos resultados que la versión en Python.

`Python` `Cython`

## Elegibilidad de préstamos (2024)

**Minería de datos, UNSAAC. Trabajo en equipo de cinco personas.** Siete clasificadores comparados sobre 19.095 casos de prueba. Los métodos de ensamble (Gradient Boosting, Random Forest y XGBoost) llegaron a 0,815 de exactitud; los demás quedaron entre 0,719 y 0,742.

`scikit-learn` `XGBoost`

## Derivación automática de expedientes

Prototipo para sugerir a qué área enviar un expediente según su asunto, pensado para una oficina de una universidad pública. Usa TF-IDF con regresión logística, y el modelo se exporta a JSON para funcionar dentro del navegador, sin servidor. No publico el código ni los datos porque se entrenó con trámites reales.

`scikit-learn` `JavaScript`

## Certificación de freeCodeCamp (2025)

Cinco proyectos de *Machine Learning with Python*:

- **Piedra, papel o tijera:** 14 modelos de Márkov compiten por predecir la jugada del rival. Superó el 60 % exigido por freeCodeCamp contra los cuatro rivales en todas las partidas medidas. [Código](https://github.com/sebastian-macedo/boilerplate-rock-paper-scissors)
- **Clasificador de SMS no deseados:** 97,3 % de exactitud en validación.
- **Costos de salud:** regresión con un error medio de 2.062 dólares; el reto pedía menos de 3.500.
- **Gatos y perros:** CNN con 66 % de exactitud; el reto pedía 63 %.
- **Recomendador de libros:** vecinos más cercanos.
