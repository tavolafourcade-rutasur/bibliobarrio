import pytest
from fastapi.testclient import TestClient

import main


@pytest.fixture(autouse=True)
def catalogo_de_ejemplo():
    """Cada test parte del catálogo de ejemplo, sin cambios de otros tests."""
    main.libros.clear()
    main.libros.update(main.cargar_libros())


@pytest.fixture
def cliente():
    return TestClient(main.app)
