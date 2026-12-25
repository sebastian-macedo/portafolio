# Planificación de un rover con PDDL

Un vehículo recoge rocas en distintos lugares y las lleva a un laboratorio. Algunos caminos son de un solo sentido, así que el orden importa.

- `domain.pddl`: las tres acciones posibles, que son moverse, recoger y entregar.
- `problem1.pddl` a `problem3.pddl`: tres mapas, con más rocas, laboratorios y otro punto de partida.
- `resolver.py`: búsqueda en anchura que encuentra el plan más corto.

```bash
python resolver.py
```

| Problema | Acciones del plan óptimo |
|---|---|
| 1 | 10 |
| 2 | 12 |
| 3 | 10 |

El planificador Delfi 1 obtuvo el mismo costo para el problema 1.

`resolver.py` conoce solo este dominio. Para otros archivos PDDL usa un planificador general, como Fast Downward.
