# modelos/cliente.py
# Clase que representa a un cliente del restaurante

class Cliente:
    def __init__(self, nombre, cedula):
        self.nombre = nombre
        self.cedula = cedula
        self.pedidos = []  # Lista de productos que ha pedido

    def agregar_pedido(self, producto):
        # Añade un producto a los pedidos del cliente
        self.pedidos.append(producto)

    def calcular_total(self):
        # Suma el precio de todos los productos pedidos
        return sum(p.precio for p in self.pedidos)

    def mostrar_pedidos(self):
        # Muestra los pedidos del cliente
        if not self.pedidos:
            print("   Sin pedidos registrados.")
        for p in self.pedidos:
            print(f"   - {p}")
        print(f"   Total a pagar: ${self.calcular_total():.2f}")

    def __str__(self):
        return f"Cliente: {self.nombre} | Cédula: {self.cedula}"