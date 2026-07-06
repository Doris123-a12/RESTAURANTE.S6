from modelos.producto import Producto


# Clase que administra los productos del restaurante
class Restaurante:

    def __init__(self) -> None:
        self.productos: list[Producto] = []

    # Agregar un producto a la lista
    def agregar_producto(self, producto: Producto) -> None:
        self.productos.append(producto)

    #  Productos registrados
    def mostrar_productos(self) -> None:

        print(" COMIDAS DEL RESTAURANTE")

        for producto in self.productos:
            producto.mostrar_informacion()
            print()