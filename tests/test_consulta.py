def test_un_libro_disponible_muestra_su_titulo_y_estado(cliente):
    respuesta = cliente.get("/libros/NOV-0142")

    assert respuesta.status_code == 200
    libro = respuesta.json()
    assert libro["titulo"] == "La ciudad y los perros"
    assert libro["estado"] == "disponible"
    assert libro["vence"] is None


def test_un_libro_prestado_muestra_la_fecha_en_que_vuelve(cliente):
    respuesta = cliente.get("/libros/NOV-0087")

    assert respuesta.status_code == 200
    libro = respuesta.json()
    assert libro["estado"] == "prestado"
    assert libro["vence"] == "2026-12-30"


def test_la_consulta_no_revela_que_socio_tiene_el_libro(cliente):
    respuesta = cliente.get("/libros/NOV-0087")

    assert "socio" not in respuesta.json()
