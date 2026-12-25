"""Halla el plan óptimo del rover con búsqueda en anchura y comprueba su costo.

No es un planificador general: conoce las tres acciones de domain.pddl
(move, pick-up, deliver) y lee del problema el mapa, las rocas y los laboratorios.
"""
import re
import sys
from collections import deque
from pathlib import Path


def leer(ruta):
    texto = re.sub(r";.*", "", Path(ruta).read_text(encoding="utf-8"))
    inicio, meta = texto.split("(:goal")
    hechos = [h.split() for h in re.findall(r"\(([^()]+)\)", inicio.split("(:init")[1])]
    por = lambda nombre: [h[1:] for h in hechos if h[0] == nombre]
    return {
        "rover": por("at")[0][1],
        "caminos": por("connected"),
        "rocas": dict(por("rock-at")),
        "con_muestra": {r for r, in por("has-sample")},
        "labs": {l for l, in por("lab-at")},
        "meta": set(re.findall(r"analyzed (\S+?)\)", meta)),
    }


def resolver(p):
    # Estado: lugar del rover, rocas que carga y rocas ya analizadas.
    inicial = (p["rover"], frozenset(), frozenset())
    cola, vistos = deque([(inicial, [])]), {inicial}
    while cola:
        (lugar, carga, listas), plan = cola.popleft()
        if p["meta"] <= listas:
            return plan
        opciones = [((b, carga, listas), f"move {a} {b}") for a, b in p["caminos"] if a == lugar]
        opciones += [((lugar, carga | {r}, listas), f"pick-up {r} {lugar}") for r, l in p["rocas"].items()
                     if l == lugar and r in p["con_muestra"] and r not in carga | listas]
        if lugar in p["labs"]:
            opciones += [((lugar, carga - {r}, listas | {r}), f"deliver {r} {lugar}") for r in carga]
        for estado, accion in opciones:
            if estado not in vistos:
                vistos.add(estado)
                cola.append((estado, plan + [accion]))
    return None


if __name__ == "__main__":
    carpeta = Path(__file__).parent
    for ruta in sys.argv[1:] or sorted(carpeta.glob("problem*.pddl")):
        plan = resolver(leer(ruta))
        print(f"{Path(ruta).name}: costo {len(plan)}\n  " + "\n  ".join(plan))
    # El planificador Delfi 1 también dio costo 10 para el primer problema.
    assert len(resolver(leer(carpeta / "problem1.pddl"))) == 10
