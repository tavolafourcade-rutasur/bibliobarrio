"""BiblioBarrio: API de préstamos de una biblioteca comunitaria."""

import json
from pathlib import Path

from fastapi import FastAPI

RUTA_DATOS = Path(__file__).parent / "datos" / "libros.json"


def cargar_libros() -> dict:
    """Lee el catálogo de ejemplo y lo indexa por código de libro."""
    with RUTA_DATOS.open(encoding="utf-8") as archivo:
        return {libro["codigo"]: libro for libro in json.load(archivo)}


app = FastAPI(title="BiblioBarrio")
libros = cargar_libros()


@app.get("/")
def estado_del_servicio():
    return {"servicio": "BiblioBarrio", "libros_en_catalogo": len(libros)}
