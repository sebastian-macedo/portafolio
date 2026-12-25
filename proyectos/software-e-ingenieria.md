# Software, IA generativa y otros proyectos

## Cuentos en video con IA generativa

**Proyecto propio.** Convierte un guion en un video vertical narrado, con ilustraciones, animación, voz y música. Casi todo corre en una PC de casa con una RTX 3060 de 12 GB.

```mermaid
flowchart LR
    A[Guion en JSON] --> B[Ilustraciones<br>Qwen-Image-Edit]
    B --> C[Animación<br>Wan 2.2]
    B --> D[Efecto 2.5D<br>mapa de profundidad]
    A --> E[Voz<br>ElevenLabs o Piper]
    C --> F[Montaje<br>FFmpeg]
    D --> F
    E --> F
```

- Un solo comando ejecuta todas las etapas y repite solo lo que falta, así que corregir una página no obliga a rehacer el video.
- La animación bajó de 265 a 72 segundos por clip al cambiar a un modelo destilado de 4 pasos.
- Agrupar las tareas por modelo evita recargar 19 GB en cada imagen. Un pedido completo toma entre 41 y 45 minutos.
- Al final comprueba que el video cumpla el formato que aceptan los celulares.

El código no se publica porque trabaja con fotos de clientes.

`Python` `ComfyUI` `FFmpeg` `modelos de difusión`

## Mapas turísticos de Cusco y Perú

Mapas interactivos para web y una versión para impresión en gran formato. Los ríos salen de OpenStreetMap: un script los descarga con Overpass, une los tramos sueltos, simplifica el trazado y genera el archivo que usa el mapa.

`Python` `Leaflet` `Shapely` `OpenStreetMap`

## Planificación automática de un rover

**Maestría en Inteligencia Artificial. Trabajo individual.** Modelé en PDDL un vehículo que recoge rocas y las lleva a un laboratorio, y lo resolví con el planificador Delfi 1. El plan óptimo del primer problema cuesta 10 acciones. Para este repositorio agregué un buscador en Python que llega al mismo costo. [Ver modelos y código](../codigo/planificacion-rover/).

`PDDL` `Python`

## Plataforma de admisión de posgrado (2023-2024)

Desarrollo full stack para la Escuela de Posgrado de la UNSAAC: registro de postulantes, roles, carga de documentos y seguimiento. El código pertenece a la institución.

`Angular` `Spring Boot` `Java` `TypeScript` `API REST`

## Gestión de un colegio profesional (2024)

Proyecto del curso de Desarrollo de Software II. API REST en C# con ASP.NET y base de datos en SQL Server para manejar miembros, pagos, documentos, certificaciones y renovaciones. Tiene 6 tablas, 30 procedimientos almacenados y 30 rutas.

`C#` `ASP.NET` `SQL Server`

## Sistema de supervisión con agente de IA

**Investigación de maestría, en curso.** Propuesta de un sistema web que ayuda a ordenar un proceso de supervisión hoy manual, con un agente de IA que asiste y una persona que decide. Metodología *Design Science Research*.

## Generador de resoluciones (2024)

Lee una hoja de Excel, valida fechas y campos vacíos, escribe los números en letras y produce una resolución de Word por fila.

`pandas` `docxtpl` `num2words`

## Sistema de inventario por consola

Gestión de productos y ventas para una red de tiendas, con clases de datos, excepciones propias y carga de archivos CSV que tolera columnas con nombres distintos.

`Python`

## Multiplicación de matrices en paralelo

Proyecto en grupo del curso de Programación Paralela, en C++ con OpenMP. [Repositorio](https://github.com/sebastian-macedo/GrupoParalela).

## Simulación de un proceso de producción

Proyecto del curso de Modelado y Simulación, con ProModel. [Repositorio](https://github.com/sebastian-macedo/ProyectoDeProduccionModelado).

## Otros trabajos universitarios

Traductor con Flex y Bison, calculadora gráfica en C#, métodos numéricos en Python, y estructuras de datos en Java y C#. Todavía no están publicados.
