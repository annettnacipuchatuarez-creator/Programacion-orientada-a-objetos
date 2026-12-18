# main.py
# Punto de arranque del programa

from modelos.producto import Producto
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante


def main():
    # Crear el restaurante
    restaurante = Restaurante("Sabor Amazónico")

    # Crear productos
    p1 = Producto("Maito de pescado", 6.50, "Plato fuerte")
    p2 = Producto("Jugo de naranjilla", 1.75, "Bebida")
    p3 = Producto("Tigrillo", 4.00, "Desayuno")

    # Agregarlos al servicio
    for p in (p1, p2, p3):
        restaurante.agregar_producto(p)

    # Crear clientes y agregarlos
    c1 = Cliente("Anett Tuarez", "1251277792")
    c2 = Cliente("Luis Mora", "0987654321")
    restaurante.agregar_cliente(c1)
    restaurante.agregar_cliente(c2)

    # Registrar pedidos
    restaurante.registrar_pedido("1251277792", "Maito de pescado")
    restaurante.registrar_pedido("1251277792", "Jugo de naranjilla")
    restaurante.registrar_pedido("0987654321", "Tigrillo")

    # Mostrar información organizada
    restaurante.mostrar_menu()
    restaurante.mostrar_clientes()


# Solo se ejecuta si corremos este archivo directamente
if __name__ == "__main__":
    main()