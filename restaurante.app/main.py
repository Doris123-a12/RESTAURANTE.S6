from modelos.platillo import Platillo
from modelos.bebida import Bebida
from servicios.restaurante import Restaurante

# Crear el servicio del restaurante
restaurante = Restaurante()

# Crear objetos de tipo Platillo
platillo1 = Platillo(
    "Cuy Asado",
    9.50,
    True,
    20)

platillo2 = Platillo(
    "Fritada de conejo",
    5.99,
    True,
    15)

# Crear objetos de tipo Bebida
bebida1 = Bebida(
    "Limonada",
    2.50,
    True,
    "Mediana")
bebida2 = Bebida(
    "Gaseosa",
    1.25,
    False,
    "Grande")
# Agregar los productos al restaurante
restaurante.agregar_producto(platillo1)
restaurante.agregar_producto(platillo2)
restaurante.agregar_producto(bebida1)
restaurante.agregar_producto(bebida2)

# Demostración de encapsulación
platillo1.cambiar_precio(10.00)

# Se intenta asignar un precio incorrecto genera error
bebida2.cambiar_precio(-5.00)

# polimorfismo, ya que cada objeto ejecuta su propia versión de informacion 
restaurante.mostrar_productos()

