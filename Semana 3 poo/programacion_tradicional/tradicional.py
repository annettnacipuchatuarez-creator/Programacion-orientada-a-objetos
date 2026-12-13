"""
Programa 1: Programación Tradicional
Sistema básico de gestión de mascotas utilizando variables y funciones.
No utiliza clases ni objetos.
"""


def registrar_mascota() -> dict:
    """Solicita por teclado los datos básicos de una mascota y los retorna en un diccionario."""
    print("\n--- Registro de mascota (Enfoque Tradicional) ---")
    nombre = input("Ingrese el nombre de la mascota: ").strip()
    especie = input("Ingrese la especie de la mascota (ej. Perro, Gato): ").strip()

    while True:
        edad_texto = input("Ingrese la edad de la mascota (en años): ").strip()
        try:
            edad = int(edad_texto)
            if edad < 0:
                print("La edad no puede ser negativa. Intente nuevamente.")
                continue
            break
        except ValueError:
            print("Entrada no válida. Debe ingresar un número entero para la edad.")

    return {
        "nombre": nombre,
        "especie": especie,
        "edad": edad,
    }


def mostrar_mascota(mascota: dict) -> None:
    """Muestra en pantalla la información registrada de la mascota de forma organizada."""
    print("\n==========================================")
    print("       INFORMACIÓN DE LA MASCOTA")
    print("==========================================")
    print(f"Nombre  : {mascota['nombre']}")
    print(f"Especie : {mascota['especie']}")
    print(f"Edad    : {mascota['edad']} {'año' if mascota['edad'] == 1 else 'años'}")
    print("==========================================\n")


def main() -> None:
    """Coordina el flujo principal del programa tradicional."""
    mascota_registrada = registrar_mascota()
    mostrar_mascota(mascota_registrada)


if __name__ == "__main__":
    main()