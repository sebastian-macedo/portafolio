"""Filtro de mediana adaptativo (AMF) con conmutación, implementado con NumPy.

Elimina ruido sal y pimienta. La ventana crece solo donde la mediana local
sigue contaminada y solo se reemplazan los píxeles que son impulsos.

Referencias: Hwang y Haddad (1995); Gonzalez y Woods (2018).
"""
import numpy as np


def stats_ventana(canal, w):
    """Mínimo, máximo y mediana de cada vecindario w x w."""
    r = w // 2
    relleno = np.pad(canal, r, mode="reflect").astype(np.int16)
    h, a = canal.shape
    vecinos = np.stack([relleno[dy:dy + h, dx:dx + a] for dy in range(w) for dx in range(w)])
    return vecinos.min(axis=0), vecinos.max(axis=0), np.median(vecinos, axis=0)


def amf_canal(canal, w_max=7):
    canal = canal.astype(np.int16)
    salida = canal.copy()
    pendiente = np.ones(canal.shape, dtype=bool)
    for w in range(3, w_max + 1, 2):
        z_min, z_max, z_med = stats_ventana(canal, w)
        # Nivel A: la mediana no es un impulso.
        resolver = pendiente & (z_med > z_min) & (z_med < z_max)
        # Nivel B: el píxel central es un impulso, así que se reemplaza.
        impulso = (canal <= z_min) | (canal >= z_max)
        reemplazar = resolver & impulso
        salida[reemplazar] = z_med[reemplazar]
        pendiente &= ~resolver
    # Zonas sin mediana confiable: se usa la de la ventana más grande.
    salida[pendiente] = z_med[pendiente]
    return salida.clip(0, 255).astype(np.uint8)


def filtro_mediana_adaptativo(img, w_max=7):
    """Acepta imágenes uint8 en gris (H, W) o a color (H, W, C)."""
    if w_max < 3 or w_max % 2 == 0:
        raise ValueError("w_max debe ser impar y mayor o igual a 3")
    if img.ndim == 2:
        return amf_canal(img, w_max)
    return np.stack([amf_canal(img[..., c], w_max) for c in range(img.shape[2])], axis=2)


def agregar_sal_y_pimienta(img, p, rng):
    """Daña una fracción p de los píxeles, mitad blancos y mitad negros."""
    salida = img.copy()
    sorteo = rng.random(img.shape[:2])
    salida[sorteo < p / 2] = 255
    salida[sorteo > 1 - p / 2] = 0
    return salida


def psnr(original, procesada):
    mse = np.mean((original.astype(float) - procesada.astype(float)) ** 2)
    return float("inf") if mse == 0 else 10 * np.log10(255 ** 2 / mse)


if __name__ == "__main__":
    # Autocomprobación: el AMF debe superar a la mediana fija de 3x3.
    y, x = np.mgrid[0:200, 0:200]
    limpia = (120 + 60 * np.sin(x / 9) * np.cos(y / 13)).astype(np.uint8)
    for p in (0.05, 0.20, 0.30):
        ruidosa = agregar_sal_y_pimienta(limpia, p, np.random.default_rng(42))
        fija = stats_ventana(ruidosa, 3)[2].astype(np.uint8)
        a, b = psnr(limpia, filtro_mediana_adaptativo(ruidosa)), psnr(limpia, fija)
        print(f"ruido {p:.0%}: AMF {a:.1f} dB, mediana 3x3 {b:.1f} dB")
        assert a > b
