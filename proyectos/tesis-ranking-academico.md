# Algoritmos de videojuegos para detectar bajo rendimiento académico

**Tesis de ingeniería, UNSAAC, 2025. Trabajo individual.**
Título: *Estudio comparativo de modelos de clasificación basados en ELO, Glicko-2 y TrueSkill en la detección de estudiantes con bajo rendimiento en el periodo post-COVID de la Universidad Nacional de San Antonio Abad del Cusco.*

## La idea

ELO, Glicko-2 y TrueSkill ordenan jugadores según a quién le ganan. Apliqué lo mismo a las notas: cada curso es un torneo, y dos estudiantes del mismo curso se «enfrentan» comparando su nota. Así el resultado depende de cómo le fue a cada uno frente a su grupo, y no solo del promedio.

## Datos

- 413.791 registros académicos de 25.162 estudiantes, semestres 2023-I a 2024-II.
- 99,76 % de registros válidos después de la limpieza.
- Los registros estaban en un PDF de más de 3.000 páginas. Los extraje y convertí a tabla con Python.

Los datos son personales y **no se publican aquí**, ni siquiera sin nombres.

## Resultados

Correlación de cada sistema con el promedio ponderado acumulado:

| Algoritmo | Pearson (r) | Spearman (ρ) | Dónde destacó |
|---|---|---|---|
| ELO | 0,7970 | 0,4630 | Casos críticos: detectó al 67,6 % de quienes tenían promedio menor a 5 |
| Glicko-2 | **0,8213** | **0,7948** | Mejor correlación general |
| TrueSkill (TTT-D) | 0,8078 | 0,7783 | Zona límite, notas entre 9,5 y 13,5; el más rápido (1,86 cursos por segundo) |

Los tres coincidieron en 841 estudiantes, el 49,4 % de los señalados con bajo rendimiento.

## Límites

- Los ratings se calculan con las mismas notas que forman el promedio. La correlación mide coherencia entre ambos, no capacidad para predecir el futuro.
- Usé versiones adaptadas al contexto académico, con parámetros iniciales calculados para cada curso.
- El siguiente paso natural es entrenar con unos semestres y validar con los siguientes.

## Código

[`codigo/ranking-academico`](../codigo/ranking-academico/) contiene los tres algoritmos escritos desde cero, comprobados con valores publicados, y una demostración con estudiantes ficticios. Es una versión nueva para este portafolio, no el código con el que se obtuvo la tabla de arriba.

## Antecedente: trabajo de bachillerato (2024)

*Modelos de algoritmos de emparejamiento aplicados a clasificación de estudiantes por reportes de notas.* Primera prueba de la idea, con un conjunto de datos público de una universidad de Pakistán. Correlaciones con el promedio: ELO 0,9675, Glicko-2 0,9694 y TrueSkill 0,9863. No se comparan con las de la tesis porque los datos son otros.

`Python` `pandas` `NumPy` `SciPy` `Camelot` `PyPDF2` `Matplotlib`
