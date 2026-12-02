# Bitácora del laboratorio

1. ¿Qué breakpoint colocaste y qué valores de `cantidad` y `_stock` observaste?

breakpoint en la linea 11 de `03_debugging/inventario_con_error.py`, en el condicional `if cantidad > 0 and cantidad >= self._stock:` dentro de  `def vender`. Al iniciar el depurador y revisar las variables locales (`Locals`), vi que `cantidad` tenia el valor 5 y `self._stock` tenia el valor 3. Al avanzar un paso, la condicion se evaluo como verdadera en el if (`5 > 0 and 5 >= 3`) y modifico `self._stock` a `-2` (3-5).


2. ¿Cuál era la condición defectuosa de `inventario_con_error.py`? ¿Por qué permitía un stock negativo?

La condicion defectuosa era poner `cantidad >= self._stock` en lugar de `cantidad <= self._stock`. Al tener el signo al reves, el programa solo autorizaba la venta cuando la cantidad solicitada era mayor o igual a la existencia disponible (impidiendo vender cuando habia suficiente stock y permitiendo vender mas unidades de las que realmente habia, por lo que al restar `self._stock -= cantidad` dejaba el atributo en valores negativos como `-2`).

3. ¿Cómo comprobaste que tu corrección funciona, incluido el caso límite de vender exactamente el stock?

En `03_debugging/inventario_corregido.py` cambie el `>=` por `<=`. Probe intentar vender `5` teniendo `3` en stock y la llamada `articulo.vender(5)` devolvio  `False` sin cambiar los `3` que habia. Tambien probe vender los `3` disponibles (`vender(3)`): devolvio `True` y el stock quedo en `0`, y al intentar vender despues devolvio `False`.

4. Describe una prueba pytest que falló, qué significó y cómo la resolviste.

En `01_biblioteca/test_biblioteca.py`, al escribir inicialmente `test_busqueda_inexistente` utilice `assert b.buscar_por_titulo("X") is ""`. Al ejecutar `pytest`, la prueba fallo con un `AssertionError` (`assert None is ''`), lo que significo que el metodo `buscar_por_titulo` devuelve `None` y no una cadena vacia `""` cuando no encuentra coincidencias. Para resolverlo se corrigio la asercion a `assert b.buscar_por_titulo("X") is None`, donde los 5 tests de la suite pasaron en verde.


5. ¿Qué hace `from producto import Producto` y desde qué carpeta ejecutaste el programa?

Esa linea trae la clase `Producto` desde el archivo `producto.py` para poder usarla dentro de `pedido.py` y `main.py` sin tener que volver a escribirla. Ejecute el programa y las pruebas (`python main.py` y `python -m pytest -v`) directamente desde la carpeta `02_pedidos`, porque ahi es donde estan todos esos archivos juntos.