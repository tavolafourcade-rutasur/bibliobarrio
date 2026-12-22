from datetime import date, timedelta


def test_prestar_un_libro_disponible_lo_deja_prestado_por_14_dias(cliente):
    respuesta = cliente.post("/prestamos", json={"codigo": "NOV-0142", "socio": "S-031"})

    assert respuesta.status_code == 201
    prestamo = respuesta.json()
    assert prestamo["estado"] == "prestado"
    assert prestamo["vence"] == (date.today() + timedelta(days=14)).isoformat()
    assert cliente.get("/libros/NOV-0142").json()["estado"] == "prestado"


def test_un_libro_ya_prestado_no_se_presta_de_nuevo(cliente):
    respuesta = cliente.post("/prestamos", json={"codigo": "NOV-0087", "socio": "S-031"})

    assert respuesta.status_code == 409
    assert respuesta.json()["detail"] == (
        "El libro NOV-0087 ya está prestado y vuelve el 2026-12-30. "
        "No se puede prestar hasta que lo devuelvan."
    )
    assert cliente.get("/libros/NOV-0087").json()["vence"] == "2026-12-30"
