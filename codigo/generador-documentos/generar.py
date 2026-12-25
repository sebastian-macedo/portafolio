"""Genera un documento de Word por persona a partir de una lista de observaciones.

Uso: python generar.py observaciones.csv directorio.csv carpeta_salida [numero_inicial]

Los nombres se cruzan con el directorio aunque tengan tildes, otro orden o erratas.
Lo que no alcanza el umbral no se adivina: se informa para revisarlo a mano.
"""
import csv
import sys
import unicodedata
from collections import defaultdict
from difflib import SequenceMatcher
from pathlib import Path

from docx import Document

UMBRAL = 0.88  # parecido mínimo para aceptar un nombre


def normalizar(nombre):
    """Sin tildes, en mayúsculas y con las palabras ordenadas."""
    sin_tildes = unicodedata.normalize("NFKD", nombre).encode("ascii", "ignore").decode()
    return " ".join(sorted(sin_tildes.upper().split()))


def buscar(nombre, directorio):
    """Devuelve (persona, parecido); persona es None si no hay una coincidencia clara."""
    clave = normalizar(nombre)
    puntajes = sorted(
        ((SequenceMatcher(None, clave, normalizar(p["nombre"])).ratio(), i) for i, p in enumerate(directorio)),
        reverse=True,
    )
    if not puntajes or puntajes[0][0] < UMBRAL:
        return None, puntajes[0][0] if puntajes else 0.0
    # Dos personas igual de parecidas: mejor que decida alguien.
    if len(puntajes) > 1 and puntajes[0][0] == puntajes[1][0]:
        return None, puntajes[0][0]
    return directorio[puntajes[0][1]], puntajes[0][0]


def agrupar(observaciones, directorio):
    grupos, dudosos = defaultdict(list), []
    for fila in observaciones:
        persona, parecido = buscar(fila["nombre"], directorio)
        if persona:
            grupos[persona["codigo"]].append(fila)
        else:
            dudosos.append((fila["nombre"], fila["expediente"], parecido))
    return grupos, dudosos


def escribir(persona, filas, numero, carpeta):
    doc = Document()
    doc.add_heading(f"MEMORÁNDUM N.° {numero:04d}", level=1)
    doc.add_paragraph(f"Para: {persona['nombre'].title()}\nCargo: {persona['cargo']}")
    doc.add_paragraph("Se comunican las siguientes observaciones para su atención:")
    tabla = doc.add_table(rows=1, cols=2, style="Table Grid")
    tabla.rows[0].cells[0].text, tabla.rows[0].cells[1].text = "Expediente", "Observación"
    for fila in filas:
        celdas = tabla.add_row().cells
        celdas[0].text, celdas[1].text = fila["expediente"], fila["observacion"]
    ruta = carpeta / f"{numero:04d}_{persona['codigo']}.docx"
    if ruta.exists():
        raise FileExistsError(f"{ruta} ya existe; usa otra carpeta u otro número inicial")
    doc.save(ruta)
    return ruta


def leer(ruta):
    with open(ruta, encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def main(observaciones, directorio, salida, numero=1):
    personas = leer(directorio)
    grupos, dudosos = agrupar(leer(observaciones), personas)
    carpeta = Path(salida)
    carpeta.mkdir(parents=True, exist_ok=True)
    destinatarios = [p for p in personas if p["codigo"] in grupos]
    for n, p in enumerate(destinatarios, int(numero)):
        print("Creado:", escribir(p, grupos[p["codigo"]], n, carpeta))
    for nombre, expediente, parecido in dudosos:
        print(f"REVISAR: {nombre} ({expediente}), parecido {parecido:.0%}")
    return len(destinatarios), len(dudosos)


if __name__ == "__main__":
    if len(sys.argv) < 4:
        sys.exit(__doc__)
    main(*sys.argv[1:5])
