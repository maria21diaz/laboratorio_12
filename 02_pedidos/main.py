"""Implementación individual: consulta Instrucciones.md y escribe todo el código desde cero."""

from pedido import Pedido
from producto import Producto


if __name__ == "__main__":
    p1 = Producto("cuaderno", 10.0)
    p2 = Producto("lapiz", 2.5)

    pedido = Pedido("Juan Perez")
    pedido.agregar_producto(p1)
    pedido.agregar_producto(p2)

    print(p1.mostrar_info())
    print(p2.mostrar_info())
    print("Total:", pedido.calcular_total())
    print(pedido.mostrar_resumen())