# servicios/restaurante.py
# Clase que gestiona las operaciones principales del restaurante

from modelos.producto import Producto
from modelos.cliente import Cliente


class Restaurante:
    def __init__(self, nombre):
        self.nombre = nombre
        self.productos = []   # Productos disponibles
        self.clientes = []    # Clientes registrados

    def agregar_producto(self, producto):
        # Registra un producto en el menú
        self.productos.append(producto)

    def agregar_cliente(self, cliente):
        # Registra un cliente en el sistema
        self.clientes.append(cliente)

    def registrar_pedido(self, cedula, nombre_producto):
        # Busca al cliente y al producto, y asocia el pedido
        cliente = next((c for c in self.clientes if c.cedula == cedula), None)
        producto = next((p for p in self.productos
                         if p.nombre.lower() == nombre_producto.lower()), None)
        if cliente and producto:
            cliente.agregar_pedido(producto)
        else:
            print("No se pudo registrar el pedido: cliente o producto no encontrado.")

    def mostrar_menu(self):
        print(f"\n===== MENÚ DE {self.nombre.upper()} =====")
        for p in self.productos:
            print(f"  {p}")

    def mostrar_clientes(self):
        print("\n===== CLIENTES Y PEDIDOS =====")
        for c in self.clientes:
            print(c)
            c.mostrar_pedidos()