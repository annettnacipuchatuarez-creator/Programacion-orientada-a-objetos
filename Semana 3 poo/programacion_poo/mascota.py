"""
Módulo mascota.py
Define la clase Mascota bajo el paradigma de Programación Orientada a Objetos.
"""


class Mascota:
    """Representa una mascota con sus datos básicos y comportamientos."""

    def __init__(self, nombre: str, especie: str, edad: int) -> None:
        """Inicializa los atributos de una instancia de Mascota."""
        self.nombre = nombre
        self.especie = especie
        self.edad = edad

    def mostrar_informacion(self) -> None:
        """Muestra de forma organizada los datos de la mascota."""
        unidad_edad = "año" if self.edad == 1 else "años"
        print("------------------------------------------")
        print(f"Nombre  : {self.nombre}")
        print(f"Especie : {self.especie}")
        print(f"Edad    : {self.edad} {unidad_edad}")
        print("------------------------------------------")

    def hacer_sonido(self) -> None:
        """Muestra un sonido característico según la especie de la mascota."""
        especie_normalizada = self.especie.strip().lower()

        if especie_normalizada in ("perro", "canino"):
            sonido = "¡Guau, guau!"
        elif especie_normalizada in ("gato", "felino"):
            sonido = "¡Miau!"
        elif especie_normalizada in ("ave", "pájaro", "loro"):
            sonido = "¡Pío, pío!"
        elif especie_normalizada in ("vaca", "bovino"):
            sonido = "¡Muuu!"
        else:
            sonido = "Emite un sonido característico."

        print(f"{self.nombre} ({self.especie}) dice: {sonido}")