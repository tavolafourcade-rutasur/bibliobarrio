import main


def test_el_servicio_responde_con_el_tamano_del_catalogo(cliente):
    respuesta = cliente.get("/")

    assert respuesta.status_code == 200
    assert respuesta.json() == {"servicio": "BiblioBarrio", "libros_en_catalogo": 6}


def test_el_catalogo_de_ejemplo_tiene_libros_disponibles_y_prestados():
    estados = {libro["estado"] for libro in main.libros.values()}

    assert estados == {"disponible", "prestado"}
