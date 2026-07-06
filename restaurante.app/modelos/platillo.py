from modelos.producto import Producto

# Clase hija 
class Platillo(Producto):

    def __init__(
        self,
        nombre: str,
        precio: float,
        disponible: bool,
        tiempo_preparacion: int
    ) -> None:

        super().__init__(nombre, precio, disponible)
        self.tiempo_preparacion: int = tiempo_preparacion

    # Sobrescribe el método de la clase padre
    def mostrar_informacion(self) -> None:

        estado = "Disponible" if self.disponible else "No disponible"

        print(" Platillo ")
        print(f"Nombre: {self.nombre}")
        print(f"Precio: ${self.obtener_precio():.2f}")
        print(f"Tiempo de preparación: {self.tiempo_preparacion} minutos")
        print(f"Estado: {estado}")