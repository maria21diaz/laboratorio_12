"""Escribe aquí al menos 3 pruebas pytest de tu propia biblioteca.

Sugerencias: buscar título existente, rechazo de segundo préstamo,
lista de libros disponibles tras prestar uno.
"""

from biblioteca import Libro, Biblioteca

def test_busqueda_inexistente():
    b = Biblioteca()
    assert b.buscar_por_titulo("X") is ""



