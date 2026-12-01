"""Pega aquí TU implementación del prelaboratorio y amplíala durante el laboratorio.

No hay solución base ni métodos por completar: recupera tu archivo propio.
"""



class Libro:
    def __init__(self, titulo, autor, anio):
        self.titulo = titulo
        self.autor = autor
        self.anio = anio
        self._disponible = True

    def prestar(self):
        if self._disponible:
            self._disponible = False
            return True
        return False

    def devolver(self):
        self._disponible = True

    def mostrar_info(self):
        estado = "Disponible" if self._disponible else "Prestado"
        return f"'{self.titulo}' por {self.autor} ({self.anio}) - Estado: {estado}"


class Biblioteca:
    def __init__(self):
        self.libros = []

    def agregar_libro(self, libro):
        self.libros.append(libro)


    def buscar_por_titulo(self, titulo):
        for libro in self.libros:
            if libro.titulo.lower() == titulo.lower():
                return libro
        return None

    def listar_disponibles(self):
        disponibles = []
        for libro in self.libros:
            if libro._disponible:
                disponibles.append(libro)
        return disponibles

    def prestar_por_titulo(self, titulo):
        libro = self.buscar_por_titulo(titulo)
        if libro is None:
            return False
        return libro.prestar()


# ==========================================
# Pruebas 

if __name__ == "__main__":

    # a. Crea una Biblioteca y tres objetos Libro diferentes.
    biblioteca_uni = Biblioteca()
    libro1 = Libro("Cien años de soledad", "Gabriel García Márquez", 1967)
    libro2 = Libro("1984", "George Orwell", 1949)
    libro3 = Libro("El principito", "Antoine de Saint-Exupéry", 1943) 

    # b. Agrega los tres libros al catálogo.
    biblioteca_uni.agregar_libro(libro1)
    biblioteca_uni.agregar_libro(libro2)
    biblioteca_uni.agregar_libro(libro3)

    # c. Busca un libro por su título, verifica que fue encontrado y muestra su información.
    print("--- Búsqueda inicial ---")
    libro_encontrado = biblioteca_uni.buscar_por_titulo("1984")
    if libro_encontrado is not None:
        print("Libro encontrado:", libro_encontrado.mostrar_info())
    else:
        print("Libro no encontrado.")

    # d. Préstalo, muestra nuevamente la información y comprueba que cambió a «Prestado».
    print("\n--- Primer préstamo ---")
    libro_encontrado.prestar()
    print(libro_encontrado.mostrar_info())

    # e. Intenta prestarlo otra vez: no debe producirse un segundo préstamo.
    print("\n--- Intento de segundo préstamo ---")
    resultado_segundo_prestamo = libro_encontrado.prestar()
    print(f"¿Se pudo volver a prestar?: {resultado_segundo_prestamo}")
    print(libro_encontrado.mostrar_info())

    # f. Devuélvelo y comprueba que su estado es «Disponible».
    print("\n--- Devolución ---")
    libro_encontrado.devolver()
    print(libro_encontrado.mostrar_info())

    # g. Busca un título inexistente y comprueba que se obtiene None.
    print("\n--- Búsqueda de libro inexistente ---")
    busqueda_fallida = biblioteca_uni.buscar_por_titulo("Don Quijote de la Mancha")
    print("Resultado de búsqueda inexistente:", busqueda_fallida)
