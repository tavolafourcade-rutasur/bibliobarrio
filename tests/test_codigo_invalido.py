def test_un_codigo_inexistente_devuelve_404_con_un_mensaje_claro(cliente):
    respuesta = cliente.get("/libros/NOV-9999")

    assert respuesta.status_code == 404
    assert respuesta.json()["detail"] == (
        "No encontramos un libro con el código NOV-9999. Revisa el código "
        "en el lomo del libro e inténtalo de nuevo."
    )


def test_un_codigo_con_formato_invalido_devuelve_400_con_el_formato_esperado(cliente):
    respuesta = cliente.get("/libros/12345")

    assert respuesta.status_code == 400
    assert "por ejemplo NOV-0142" in respuesta.json()["detail"]
