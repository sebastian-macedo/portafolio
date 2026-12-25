"""ELO, Glicko-2 y TrueSkill (1 contra 1) escritos desde cero, sin librerías de rating.

Cada función recibe el rating actual y el resultado (1 gana, 0.5 empata, 0 pierde)
y devuelve el rating nuevo. `python ratings.py` los compara con valores publicados.
"""
from math import exp, log, pi, sqrt
from statistics import NormalDist

N = NormalDist()


def elo(ra, rb, resultado, k=32):
    esperado = 1 / (1 + 10 ** ((rb - ra) / 400))
    return ra + k * (resultado - esperado)


# --- Glicko-2 (Glickman, 2012) ---------------------------------------------
ESCALA = 173.7178  # pasa de la escala visible (1500) a la interna del algoritmo


def glicko2(jugador, partidas, tau=0.5):
    """jugador = (rating, RD, volatilidad); partidas = [(rating, RD, resultado), ...]"""
    r, rd, vol = jugador
    mu, phi = (r - 1500) / ESCALA, rd / ESCALA
    if not partidas:
        return r, ESCALA * sqrt(phi**2 + vol**2), vol

    inv_v = suma = 0
    for r_j, rd_j, s in partidas:
        g = 1 / sqrt(1 + 3 * (rd_j / ESCALA) ** 2 / pi**2)
        e = 1 / (1 + exp(-g * (mu - (r_j - 1500) / ESCALA)))
        inv_v += g**2 * e * (1 - e)
        suma += g * (s - e)
    v = 1 / inv_v
    delta = v * suma

    # Volatilidad nueva: raíz de f(x) con el algoritmo de Illinois.
    a = log(vol**2)

    def f(x):
        ex, d = exp(x), phi**2 + v + exp(x)
        return ex * (delta**2 - d) / (2 * d**2) - (x - a) / tau**2

    A = a
    if delta**2 > phi**2 + v:
        B = log(delta**2 - phi**2 - v)
    else:
        k = 1
        while f(a - k * tau) < 0:
            k += 1
        B = a - k * tau
    fA, fB = f(A), f(B)
    while abs(B - A) > 1e-6:
        C = A + (A - B) * fA / (fB - fA)
        fC = f(C)
        if fC * fB <= 0:
            A, fA = B, fB
        else:
            fA /= 2
        B, fB = C, fC
    vol = exp(A / 2)

    phi = 1 / sqrt(1 / (phi**2 + vol**2) + inv_v)
    mu += phi**2 * suma
    return 1500 + ESCALA * mu, ESCALA * phi, vol


# --- TrueSkill (Herbrich, Minka y Graepel, 2006), caso 1 contra 1 ----------
BETA, TAU = 25 / 6, 25 / 300


def trueskill(a, b, resultado, p_empate=0.10):
    """a y b = (mu, sigma). Devuelve los dos ratings nuevos."""
    if resultado == 0:
        b, a = trueskill(b, a, 1, p_empate)
        return a, b
    (mu_a, s_a), (mu_b, s_b) = a, b
    va, vb = s_a**2 + TAU**2, s_b**2 + TAU**2
    c = sqrt(2 * BETA**2 + va + vb)
    margen = N.inv_cdf((p_empate + 1) / 2) * sqrt(2) * BETA / c
    t = (mu_a - mu_b) / c
    if resultado == 1:
        x = t - margen
        v = N.pdf(x) / max(N.cdf(x), 1e-300)
        w = v * (v + x)
    else:
        arriba, abajo = margen - t, -margen - t
        z = max(N.cdf(arriba) - N.cdf(abajo), 1e-300)
        v = (N.pdf(abajo) - N.pdf(arriba)) / z
        w = v**2 + (arriba * N.pdf(arriba) - abajo * N.pdf(abajo)) / z
    return (
        (mu_a + va / c * v, sqrt(va * (1 - va / c**2 * w))),
        (mu_b - vb / c * v, sqrt(vb * (1 - vb / c**2 * w))),
    )


if __name__ == "__main__":
    def cerca(obtenido, esperado, tol):
        assert all(abs(o - e) < tol for o, e in zip(obtenido, esperado)), (obtenido, esperado)

    cerca([elo(1500, 1500, 1), elo(1400, 1800, 1)], [1516, 1429.09], 0.01)
    # Ejemplo numérico del documento de Glickman.
    cerca(glicko2((1500, 200, 0.06), [(1400, 30, 1), (1550, 100, 0), (1700, 300, 0)]),
          (1464.06, 151.52, 0.05999), 0.02)
    # Valores de referencia de la librería trueskill con sus parámetros por defecto.
    gana, pierde = trueskill((25, 25 / 3), (25, 25 / 3), 1)
    cerca(gana + pierde, (29.396, 7.171, 20.604, 7.171), 0.001)
    empate, _ = trueskill((25, 25 / 3), (25, 25 / 3), 0.5)
    cerca(empate, (25.000, 6.458), 0.001)
    print("ELO, Glicko-2 y TrueSkill coinciden con los valores de referencia.")
