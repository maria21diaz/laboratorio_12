"""Implementación individual: consulta Instrucciones.md y escribe todo el código desde cero."""

import pytest
from pedido import Pedido
from producto import Producto


def test_pedido_vacio():
    pedido = Pedido("Ana")
    assert pedido.calcular_total() == 0


def test_dos_productos():
    pedido = Pedido("Luis")
    pedido.agregar_producto(Producto("Cuaderno", 10))
    pedido.agregar_producto(Producto("Lápiz", 2.5))
    assert pedido.calcular_total() == 12.5


def test_precio_invalido():
    with pytest.raises(ValueError):
        Producto("Sensor", 0)


def test_tipo_incorrecto():
    pedido = Pedido("Carlos")
    with pytest.raises(TypeError):
        pedido.agregar_producto("texto")