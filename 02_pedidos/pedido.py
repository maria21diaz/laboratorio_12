"""Implementación individual: consulta Instrucciones.md y escribe todo el código desde cero."""

from producto import Producto


class Pedido:
    def __init__(self, cliente):
        self.cliente = cliente
        self._productos = []

    def agregar_producto(self, producto):
        if not isinstance(producto, Producto):
            raise TypeError("Se espera un Producto")
        self._productos.append(producto)

    def calcular_total(self):
        return sum(p.obtener_precio() for p in self._productos)

    def mostrar_resumen(self):
        return f"Cliente: {self.cliente} | Total: {self.calcular_total():.2f}$"