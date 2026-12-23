# BiblioBarrio

API de préstamos de una biblioteca comunitaria. Proyecto de la evaluación final del módulo
DevOps & Project Management Fundamentals (Diploma DevOps Engineer, DMC Institute).

## Casuística

Una biblioteca de barrio anota sus préstamos en un cuaderno y responde a mano, todos los días, si
un libro está disponible. BiblioBarrio guarda el estado de cada libro para que el socio lo consulte
solo y las voluntarias registren préstamos sin papel. El detalle y el acta de requerimientos están
en [docs/requerimientos.md](docs/requerimientos.md).

Los datos son de ejemplo y están en `datos/libros.json`. No hay datos reales ni secretos.

## Cómo correrlo

Necesitas Python 3.11 o superior.

```bash
python -m venv .venv
source .venv/bin/activate          # En Windows: .venv\Scripts\activate
python -m pip install -r requirements.txt
python -m uvicorn main:app --reload
```

La API queda en http://127.0.0.1:8000 y su documentación interactiva en http://127.0.0.1:8000/docs.

Para correr los tests:

```bash
python -m pytest
```

## Funciones disponibles

| Función | Cómo usarla | Historia |
|---|---|---|
| Estado del servicio | `GET /` | — |
| Consultar si un libro está disponible y, si está prestado, cuándo vuelve | `GET /libros/NOV-0142` | BIB-4 |
| Mensaje claro si el código no existe (404) o está mal escrito (400) | `GET /libros/NOV-9999` | BIB-5 |
| Registrar el préstamo de un libro por 14 días; rechaza un libro ya prestado (409) | `POST /prestamos` con `{"codigo": "NOV-0142", "socio": "S-031"}` | BIB-6 |

## Convenciones

La clave de Jira (`BIB-<n>`) va en mayúsculas en la rama, en cada commit y en el título del PR.

| Dónde | Formato | Ejemplo |
|---|---|---|
| Rama | `BIB-<n>-<descripcion-corta>` | `BIB-4-consultar-disponibilidad` |
| Commit | `BIB-<n> <Verbo en presente> <qué cambia>` | `BIB-4 Agrega la consulta de un libro por su código` |
| Título del PR | `BIB-<n> <título del elemento en Jira>` | `BIB-4 Consultar la disponibilidad de un libro por su código` |

Todo cambio entra a `main` por un pull request aprobado por un colaborador.

Los acuerdos completos (workflow, Definition of Done, backlog y métricas) están en
[docs/acuerdos-de-trabajo.md](docs/acuerdos-de-trabajo.md).

Tests: se ejecutan en cada PR con GitHub Actions (workflow CI, job `tests`).
