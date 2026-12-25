"""Ordena estudiantes ficticios con tres sistemas de rating.

Cada curso es un torneo: todos contra todos y gana la nota más alta. Como los
datos son simulados, se conoce la habilidad real y se puede medir el acierto.
"""
from itertools import combinations

import numpy as np
from scipy.stats import spearmanr

from ratings import elo, glicko2, trueskill

rng = np.random.default_rng(42)
ESTUDIANTES, CURSOS, POR_CURSO, EMPATE = 200, 40, 30, 0.5

habilidad = rng.normal(12, 2.5, ESTUDIANTES)
r_elo = [1500.0] * ESTUDIANTES
r_g2 = [(1500.0, 350.0, 0.06)] * ESTUDIANTES
r_ts = [(25.0, 25 / 3)] * ESTUDIANTES
notas = [[] for _ in range(ESTUDIANTES)]

for _ in range(CURSOS):
    grupo = rng.choice(ESTUDIANTES, POR_CURSO, replace=False)
    dificultad = rng.normal(0, 2)  # un curso difícil baja la nota de todo el grupo
    nota = {i: float(np.clip(habilidad[i] - dificultad + rng.normal(0, 2), 0, 20)) for i in grupo}
    partidas = {i: [] for i in grupo}
    for a, b in combinations(grupo, 2):
        dif = nota[a] - nota[b]
        s = 0.5 if abs(dif) < EMPATE else float(dif > 0)
        r_elo[a], r_elo[b] = elo(r_elo[a], r_elo[b], s, k=8), elo(r_elo[b], r_elo[a], 1 - s, k=8)
        r_ts[a], r_ts[b] = trueskill(r_ts[a], r_ts[b], s)
        partidas[a].append((*r_g2[b][:2], s))
        partidas[b].append((*r_g2[a][:2], 1 - s))
    # Glicko-2 actualiza por periodo: aquí, un curso completo.
    r_g2 = [glicko2(r, partidas[i]) if i in partidas else r for i, r in enumerate(r_g2)]
    for i in grupo:
        notas[i].append(nota[i])

con_notas = [i for i in range(ESTUDIANTES) if notas[i]]
real = habilidad[con_notas]
peores = set(np.argsort(real)[: len(real) // 5])
print(f"{len(con_notas)} estudiantes ficticios, {CURSOS} cursos\n")
print("| Método | Spearman con la habilidad real | Acierto en el 20 % más bajo |")
print("|---|---|---|")
for nombre, valores in {
    "Promedio simple": [np.mean(notas[i]) for i in con_notas],
    "ELO": [r_elo[i] for i in con_notas],
    "Glicko-2": [r_g2[i][0] for i in con_notas],
    "TrueSkill": [r_ts[i][0] for i in con_notas],
}.items():
    detectados = set(np.argsort(valores)[: len(peores)])
    print(f"| {nombre} | {spearmanr(real, valores)[0]:.3f} | {len(peores & detectados) / len(peores):.0%} |")
