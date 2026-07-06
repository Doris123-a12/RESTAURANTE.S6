# Clase padre que representa un producto de la app restaurante basado en el sistema de la tareaSEMANA5

class Producto:

    def __init__(self, nombre: str, precio: float, disponible: bool) -> None:
        self.nombre: str = nombre
        self.__precio: float = precio
        self.disponible: bool = disponible

    # Devuelve el precio del producto
    def obtener_precio(self) -> float:
        return self.__precio

    # Modifica el precio si el valor es válido
    def cambiar_precio(self, nuevo_precio: float) -> None:

        if nuevo_precio > 0:
            self.__precio = nuevo_precio
        else:
            print("El precio debe ser mayor que cero.")

    # Método que será sobrescrito por las clases hijas
    def mostrar_informacion(self) -> None:

        estado = "Disponible" if self.disponible else "No disponible"

        print(f"Producto: {self.nombre}")
        print(f"Precio: ${self.__precio:.2f}")
        print(f"Estado: {estado}")