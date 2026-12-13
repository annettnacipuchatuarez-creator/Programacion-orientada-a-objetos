# Taller Práctico - Semana 3: Programación Tradicional vs. Programación Orientada a Objetos

**Estudiante:** Lixxy Anette Nacipucha Tuarez

## Descripción de los programas desarrollados

Este proyecto implementa un sistema básico para gestionar y mostrar la información mínima de una mascota (**nombre**, **especie** y **edad**) en Python utilizando dos paradigmas distintos:

1. **Programación Tradicional (`programacion_tradicional/tradicional.py`):** Resuelve el problema mediante variables, diccionarios y funciones (`registrar_mascota`, `mostrar_mascota` y `main`), solicitando los datos por teclado y mostrándolos de forma organizada sin utilizar clases ni objetos.
2. **Programación Orientada a Objetos (`programacion_poo/mascota.py` y `programacion_poo/main.py`):** Modela la entidad `Mascota` dentro de `mascota.py` con los atributos `nombre`, `especie` y `edad`, junto con los métodos `mostrar_informacion()` y `hacer_sonido()`. En `main.py` se instancian objetos de `Mascota` y se ejecutan sus métodos para mostrar su información y comportamiento.

## Reflexión sobre las diferencias entre Programación Tradicional y POO

La principal diferencia entre ambos enfoques radica en cómo se organizan los datos y las acciones. En la **programación tradicional**, el diseño parte de las tareas o funciones y los datos suelen mantenerse separados o pasarse entre funciones; esto resulta sencillo y directo para scripts pequeños, pero puede volverse más difícil de mantener o ampliar cuando crecen las estructuras de datos y las dependencias entre funciones.

En cambio, la **Programación Orientada a Objetos (POO)** organiza el software alrededor de entidades que agrupan sus propios atributos (datos) y métodos (comportamientos) dentro de una clase. Al encapsular la información y las acciones de `Mascota` en su propio módulo, el código resulta más modular, legible y fácil de extender o mantener a medida que el sistema incorpora nuevas funcionalidades o entidades.