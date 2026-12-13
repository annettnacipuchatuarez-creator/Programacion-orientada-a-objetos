"""
Programa 2: Programación Orientada a Objetos
Crea instancias de la clase Mascota y ejecuta sus métodos.
"""

from mascota import Mascota


def main() -> None:
    """Crea objetos de tipo Mascota y muestra su información y sonidos."""
    print("\n=== Sistema de Gestión de Mascotas (POO) ===\n")

    # Creación de al menos dos objetos de la clase Mascota
    mascota_1 = Mascota(nombre="Luna", especie="Perro", edad=3)
    mascota_2 = Mascota(nombre="Milo", especie="Gato", edad=1)

    # Ejecución de métodos para el primer objeto
    mascota_1.mostrar_informacion()
    mascota_1.hacer_sonido()

    print()

    # Ejecución de métodos para el segundo objeto
    mascota_2.mostrar_informacion()
    mascota_2.hacer_sonido()


if __name__ == "__main__":
    main()