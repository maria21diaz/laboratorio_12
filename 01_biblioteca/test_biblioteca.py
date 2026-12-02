"""Escribe aquí al menos 3 pruebas pytest de tu propia biblioteca.

Sugerencias: buscar título existente, rechazo de segundo préstamo,
lista de libros disponibles tras prestar uno.
"""

from biblioteca import Biblioteca, Libro


def test_busqueda_inexistente():
    b = Biblioteca()
    assert b.buscar_por_titulo("X") is None


def test_buscar_por_titulo_encontrado():
    biblio = Biblioteca()
    l1 = Libro("Cien años de soledad", "Gabriel García Márquez", 1967)
    biblio.agregar_libro(l1)

    encontrado = biblio.buscar_por_titulo("cien años de soledad")
    assert encontrado is l1
    assert encontrado.titulo == "Cien años de soledad"


def test_listar_disponibles_devuelve_objetos_libro():
    biblio = Biblioteca()
    l1 = Libro("Cien años de soledad", "Gabriel García Márquez", 1967)
    l2 = Libro("1984", "George Orwell", 1949)
    biblio.agregar_libro(l1)
    biblio.agregar_libro(l2)

    biblio.prestar_por_titulo("1984")
    disponibles = biblio.listar_disponibles()

    assert len(disponibles) == 1
    assert isinstance(disponibles[0], Libro)
    assert disponibles[0].titulo == "Cien años de soledad"


def test_prestar_por_titulo_valido():
    biblio = Biblioteca()
    l1 = Libro("El principito", "Antoine de Saint-Exupéry", 1943)
    biblio.agregar_libro(l1)

    resultado = biblio.prestar_por_titulo("el principito")

    assert resultado is True
    assert l1._disponible is False
    assert biblio.listar_disponibles() == []


def test_prestar_por_titulo_ya_prestado_no_altera_estado():
    biblio = Biblioteca()
    l1 = Libro("1984", "George Orwell", 1949)
    l2 = Libro("El principito", "Antoine de Saint-Exupéry", 1943)
    biblio.agregar_libro(l1)
    biblio.agregar_libro(l2)

    assert biblio.prestar_por_titulo("1984") is True
    assert biblio.prestar_por_titulo("1984") is False
    assert l1._disponible is False
    assert l2._disponible is True

