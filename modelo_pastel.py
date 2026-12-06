"""
Semana 2 - Tecnicas de Programacion (POO)
Autora: Lixxy Anette Nacipucha Tuarez
Descripcion: Modelo basico de un pastel utilizando clases, atributos,
metodos y creacion de objetos en Python.
"""


class Pastel:
    """Representa un pastel elaborado con sus datos esenciales y acciones."""

    def __init__(self, sabor: str, porciones: int, precio_unitario: float):
        # Atributos principales del objeto (abstraccion de lo necesario para el pedido)
        self.sabor = sabor
        self.porciones = porciones
        # Atributo protegido por convención para controlar cambios de precio
        self._precio_unitario = precio_unitario

    def calcular_total(self) -> float:
        """Calcula el valor total segun las porciones y el precio por porción."""
        if self.porciones <= 0 or self._precio_unitario < 0:
            return 0.0
        return round(self.porciones * self._precio_unitario, 2)

    def actualizar_porciones(self, nuevas_porciones: int) -> None:
        """Actualiza la cantidad de porciones si el valor ingresado es valido."""
        if nuevas_porciones > 0:
            self.porciones = nuevas_porciones
        else:
            print("Aviso: la cantidad de porciones debe ser mayor que cero.")

    def mostrar_resumen(self) -> str:
        """Devuelve un resumen claro del estado actual del objeto."""
        total = self.calcular_total()
        return (
            f"Pastel de {self.sabor} | Porciones: {self.porciones} | "
            f"Precio unitario: ${self._precio_unitario:.2f} | Total: ${total:.2f}"
        )


def main() -> None:
    # Creación de dos objetos distintos a partir de la clase Pastel
    pedido_uno = Pastel("Chocolate", 12, 2.50)
    pedido_dos = Pastel("Vainilla con fresas", 8, 2.25)

    # Uso de métodos en el primer objeto
    print("--- Pedido 1 inicial ---")
    print(pedido_uno.mostrar_resumen())
    pedido_uno.actualizar_porciones(16)
    print("Pedido 1 tras actualizar porciones:")
    print(pedido_uno.mostrar_resumen())

    print()

    # Uso de métodos en el segundo objeto
    print("--- Pedido 2 ---")
    print(pedido_dos.mostrar_resumen())


if __name__ == "__main__":
    main()