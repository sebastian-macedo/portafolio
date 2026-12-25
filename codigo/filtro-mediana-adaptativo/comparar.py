"""Compara el AMF con cv2.medianBlur y genera comparacion.png.

Usa la foto de Grace Hopper incluida en matplotlib (dominio público).
"""
import cv2
import matplotlib.cbook as cbook
import matplotlib.pyplot as plt
import numpy as np

from amf import agregar_sal_y_pimienta, filtro_mediana_adaptativo, psnr

with cbook.get_sample_data("grace_hopper.jpg") as f:
    limpia = plt.imread(f, format="jpg")

print("| Ruido | Sin filtrar | Mejor `medianBlur` | AMF propio | Ventaja |")
print("|---|---|---|---|---|")
for p in (0.05, 0.10, 0.20, 0.30):
    ruidosa = agregar_sal_y_pimienta(limpia, p, np.random.default_rng(42))
    k = max((3, 5, 7), key=lambda k: psnr(limpia, cv2.medianBlur(ruidosa, k)))
    fija, amf = cv2.medianBlur(ruidosa, k), filtro_mediana_adaptativo(ruidosa)
    a, b = psnr(limpia, amf), psnr(limpia, fija)
    print(f"| {p:.0%} | {psnr(limpia, ruidosa):.1f} dB | {b:.1f} dB (k={k}) | {a:.1f} dB | +{a - b:.1f} dB |")

# La figura usa el último nivel de ruido (30 %).
zona = np.s_[40:300, 130:390]
fig, ejes = plt.subplots(1, 4, figsize=(14, 4))
for eje, titulo, img in zip(ejes, ("Original", "Ruido 30 %", f"medianBlur ({b:.1f} dB)", f"AMF propio ({a:.1f} dB)"),
                            (limpia, ruidosa, fija, amf)):
    eje.imshow(img[zona])
    eje.set_title(titulo)
    eje.axis("off")
fig.tight_layout()
fig.savefig("comparacion.png", dpi=90)
