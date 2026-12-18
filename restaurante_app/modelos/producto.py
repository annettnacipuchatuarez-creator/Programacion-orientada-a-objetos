# modelos/producto.py
# Clase que representa un producto del restaurante (plato o bebida)

class Producto:
    def __init__(self, nombre, precio, categoria):
        # Constructor: se ejecuta al crear un producto
        self.nombre = nombre
        self.precio = precio
        self.categoria = categoria

    def mostrar_info(self):
        # Muestra la información del producto en consola
        print(self)

    def __str__(self):
        # Representación del objeto como texto
        return f"{self.nombre} ({self.categoria}) - ${self.precio:.2f}"