# Portafolio de Sebastian Macedo

Ingeniero Informático y de Sistemas, Cusco, Perú. Trabajo con automatización de procesos, análisis de datos y aprendizaje automático. Curso una maestría en Inteligencia Artificial.

**[Ver la página web](https://sebastian-macedo.github.io/portafolio/)** · [LinkedIn](https://www.linkedin.com/in/sebastian-israel-macedo-gheiler) · [Perfil de GitHub](https://github.com/sebastian-macedo)

![Comparación del filtro propio con OpenCV](codigo/filtro-mediana-adaptativo/comparacion.png)

## Empieza por aquí

| Si te interesa | Mira |
|---|---|
| Automatización en una empresa real | [Cinco generadores de documentos y un proceso anual de reportes](proyectos/automatizacion-laboral.md) |
| Investigación con datos | [Tesis: ELO, Glicko-2 y TrueSkill para detectar bajo rendimiento](proyectos/tesis-ranking-academico.md) |
| Código que puedes ejecutar | [Carpeta `codigo`](#código-ejecutable) |
| IA generativa | [Cuentos en video de principio a fin](proyectos/software-e-ingenieria.md#cuentos-en-video-con-ia-generativa) |

## Todos los proyectos

| Área | Contenido |
|---|---|
| [Automatización laboral](proyectos/automatizacion-laboral.md) | Documentos, reportes, Power BI, segmentación, planificación, SQL Server y VBA |
| [Tesis y bachillerato](proyectos/tesis-ranking-academico.md) | 413.791 registros académicos analizados con tres sistemas de rating |
| [Visión artificial](proyectos/vision-artificial.md) | Papas nativas, filtro de ruido y clasificación de personajes |
| [Aprendizaje automático y lenguaje](proyectos/machine-learning.md) | Riesgo crediticio, anomalías médicas, textos en español y etiquetado gramatical |
| [Software e ingeniería](proyectos/software-e-ingenieria.md) | IA generativa, mapas, planificación, desarrollo web y trabajos universitarios |

También: [formación y certificaciones](formacion.md) · [lecturas recomendadas](lecturas.md)

## Código ejecutable

Cada carpeta funciona por sí sola y trae una comprobación automática.

| Proyecto | Qué demuestra | Comprobación |
|---|---|---|
| [Filtro de mediana adaptativo](codigo/filtro-mediana-adaptativo/) | Procesamiento de imágenes con NumPy | Supera a la mediana fija en tres niveles de ruido |
| [Ranking académico](codigo/ranking-academico/) | ELO, Glicko-2 y TrueSkill sin librerías | Coincide con valores publicados |
| [Generador de documentos](codigo/generador-documentos/) | Cruce de nombres con erratas y salida en Word | Prueba con datos ficticios |
| [Planificación de un rover](codigo/planificacion-rover/) | Modelado en PDDL y búsqueda de planes | Halla el plan óptimo de 10 acciones |

```bash
git clone https://github.com/sebastian-macedo/portafolio.git
cd portafolio
pip install -r requirements.txt
python codigo/ranking-academico/ratings.py
```

## Cómo leer las cifras

- Los resultados salen de los cuadernos, informes o pruebas de cada proyecto. Donde hay un límite importante, está escrito junto a la cifra.
- Los trabajos en equipo están indicados como tales.
- No se publican datos de personas, código de empleadores ni documentos internos. En su lugar hay descripciones generales y ejemplos con datos ficticios.

## Licencia

El código de la carpeta `codigo` tiene licencia [MIT](LICENSE). Los textos son de autoría propia, con todos los derechos reservados.
