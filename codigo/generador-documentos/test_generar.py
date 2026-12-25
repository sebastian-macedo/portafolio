"""python test_generar.py"""
import tempfile
from pathlib import Path

from docx import Document

from generar import agrupar, buscar, leer, main

aqui = Path(__file__).parent / "ejemplo"
directorio, filas = leer(aqui / "directorio.csv"), leer(aqui / "observaciones.csv")

assert buscar("prueba demo ana lucía", directorio)[0]["codigo"] == "E001"  # orden y tildes
assert buscar("BRUNO EJENPLO FICTICIO", directorio)[0]["codigo"] == "E002"  # errata
assert buscar("Persona Que No Existe", directorio)[0] is None
gemelos = [{"codigo": c, "nombre": "ANA DEMO"} for c in "AB"]
assert buscar("Ana Demo", gemelos)[0] is None  # empate: no se adivina

grupos, dudosos = agrupar(filas, directorio)
assert len(grupos["E001"]) == 2 and len(dudosos) == 1

with tempfile.TemporaryDirectory() as tmp:
    args = (aqui / "observaciones.csv", aqui / "directorio.csv", tmp, 7)
    assert main(*args) == (3, 1)
    doc = Document(Path(tmp) / "0007_E001.docx")
    assert "0007" in doc.paragraphs[0].text and len(doc.tables[0].rows) == 3
    try:
        main(*args)
        raise SystemExit("debió negarse a sobrescribir")
    except FileExistsError:
        pass
print("Todo correcto.")
