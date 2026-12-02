"""Implementación individual: consulta Instrucciones.md y escribe todo el código desde cero."""

class Producto:
    def __init__(self, nombre, precio):
        if precio <= 0:
            raise ValueError("Precio inválido")
        self.nombre = nombre
        self._precio = precio

    def obtener_precio(self):
        return self._precio

    def mostrar_info(self):
        return f"{self.nombre}: {self._precio:.2f}$"