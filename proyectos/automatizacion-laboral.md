# Automatización y análisis en una entidad microfinanciera

**Rol:** analista de datos y automatización, desde octubre de 2024.
**Código:** privado, pertenece a la organización. Aquí solo describo problemas, decisiones técnicas y resultados que puedo contar. No hay nombres, montos, reglas internas ni documentos.

Para mostrar cómo trabajo sin exponer nada interno, escribí desde cero un [generador de documentos con datos ficticios](../codigo/generador-documentos/).

## 1. Generadores de documentos

**Problema.** Las comunicaciones internas se redactaban en Word a partir de varias hojas de Excel, con nombres escritos de formas distintas y numeración correlativa.

**Solución.** Cinco aplicaciones en Python (unas 8.800 líneas), empaquetadas como ejecutables con un menú para usarlas sin instalar Python:

- Cruzan nombres en tres pasos: coincidencia exacta, coincidencia parcial y comparación aproximada con umbral. Lo dudoso se informa para revisarlo a mano.
- Agrupan todo lo de una persona en un solo documento y asignan el número correlativo.
- Conservan las plantillas institucionales: editan el XML de Word y Excel cuando las librerías habituales perderían macros o validaciones.
- Guardan una copia de respaldo antes de tocar cualquier archivo y se pueden ejecutar dos veces sin duplicar nada.

**Calidad.** 134 comprobaciones automáticas repartidas entre las cinco aplicaciones.

`Python` `pandas` `openpyxl` `python-docx` `docxtpl` `rapidfuzz` `lxml` `PyInstaller` `VBA`

## 2. Proceso anual de consolidación y reporte

**Problema.** El reporte anual dependía de un script de 729 líneas y de un notebook con código repetido.

**Solución.** Lo convertí en un paquete de 36 módulos con cinco etapas: lectura, consolidación, normalización de textos, asignación de regiones y reporte de 14 hojas con gráficos. Documenté las decisiones de arquitectura junto al código.

Después llevé la misma lógica a **Power BI**: modelo estrella con una tabla de hechos y diez dimensiones, más de 30 medidas DAX y consultas en Power Query.

**Pendiente.** Este paquete todavía no tiene pruebas automáticas, a diferencia de los generadores.

`Python` `pandas` `matplotlib` `seaborn` `rapidfuzz` `Power BI` `DAX` `Power Query`

## 3. Informe mensual de cartera

Genera un informe de Word con tablas y gráficos a partir de los datos del mes o del trimestre. Detecta solo el periodo que contienen los datos y cruza dos fuentes que no comparten identificador. Unas 3.200 líneas y 36 comprobaciones automáticas.

`pandas` `numpy` `matplotlib` `python-docx` `rapidfuzz`

## 4. Clasificación de actividades económicas

Limpia descripciones escritas a mano y las asigna a categorías con unas 49 reglas ordenadas. Tiene un modo de simulación que muestra los cambios antes de aplicarlos y deja un archivo de auditoría con cada decisión.

`Python` `expresiones regulares` `openpyxl`

## 5. Segmentación y planificación de visitas

- Agrupé sedes por tamaño con K-Means y clustering jerárquico. Elegí la solución comparando silueta, Calinski-Harabasz, Davies-Bouldin y ARI.
- Planteé el cronograma anual como un problema de programación lineal: cada sede se visita al menos una vez, sin meses seguidos y con la carga repartida.
- Calculé zonas de influencia con diagramas de Voronoi sobre mapas interactivos, a partir de direcciones públicas.

`scikit-learn` `PuLP` `SciPy` `GeoPandas` `Shapely` `Folium` `Selenium`

## 6. Base de datos para registrar observaciones

Prototipo en SQL Server con cinco tablas relacionadas y dos vistas de consulta, una de detalle y otra consolidada. Incluye el documento de requerimientos y el diagrama de clases para una futura aplicación web.

`SQL Server` `T-SQL` `modelado de datos`

## 7. Automatización con VBA y COM

Informes de Word generados desde Excel con macros, y formatos que se llenan mediante COM para respetar validaciones y macros existentes.

`VBA` `pywin32`
