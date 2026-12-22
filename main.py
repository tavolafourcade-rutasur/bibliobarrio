"""BiblioBarrio: API de préstamos de una biblioteca comunitaria."""

import json
import re
from datetime import date, timedelta
from pathlib import Path

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

RUTA_DATOS = Path(__file__).parent / "datos" / "libros.json"
FORMATO_CODIGO = re.compile(r"^[A-Z]{3}-\d{4}$")
DIAS_DE_PRESTAMO = 14


class SolicitudDePrestamo(BaseModel):
    codigo: str
    socio: str


def cargar_libros() -> dict:
    """Lee el catálogo de ejemplo y lo indexa por código de libro."""
    with RUTA_DATOS.open(encoding="utf-8") as archivo:
        return {libro["codigo"]: libro for libro in json.load(archivo)}


def buscar_libro(codigo: str) -> dict:
    """Devuelve el libro o responde con un mensaje que el socio pueda entender."""
    if not FORMATO_CODIGO.match(codigo):
        raise HTTPException(
            status_code=400,
            detail=(
                f"El código {codigo} no tiene el formato esperado. Debe tener 3 letras "
                "mayúsculas, un guion y 4 números, por ejemplo NOV-0142."
            ),
        )
    if codigo not in libros:
        raise HTTPException(
            status_code=404,
            detail=(
                f"No encontramos un libro con el código {codigo}. Revisa el código "
                "en el lomo del libro e inténtalo de nuevo."
            ),
        )
    return libros[codigo]


app = FastAPI(title="BiblioBarrio")
libros = cargar_libros()


@app.get("/")
def estado_del_servicio():
    return {"servicio": "BiblioBarrio", "libros_en_catalogo": len(libros)}


@app.get("/libros/{codigo}")
def consultar_libro(codigo: str):
    libro = buscar_libro(codigo)
    return {
        "codigo": libro["codigo"],
        "titulo": libro["titulo"],
        "autor": libro["autor"],
        "estado": libro["estado"],
        "vence": libro["vence"],
    }


@app.post("/prestamos", status_code=201)
def registrar_prestamo(solicitud: SolicitudDePrestamo):
    libro = buscar_libro(solicitud.codigo)
    if libro["estado"] == "prestado":
        raise HTTPException(
            status_code=409,
            detail=(
                f"El libro {libro['codigo']} ya está prestado y vuelve el {libro['vence']}. "
                "No se puede prestar hasta que lo devuelvan."
            ),
        )
    libro["estado"] = "prestado"
    libro["socio"] = solicitud.socio
    libro["vence"] = (date.today() + timedelta(days=DIAS_DE_PRESTAMO)).isoformat()
    return {"codigo": libro["codigo"], "estado": libro["estado"], "vence": libro["vence"]}
