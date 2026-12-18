# Sistema de Gestión de Restaurante

**Estudiante:** Lixxy Anette Nacipucha Tuarez
**Asignatura:** Programación Orientada a Objetos - Semana 4

## Descripción
Sistema básico en Python que gestiona productos, clientes y pedidos
de un restaurante usando Programación Orientada a Objetos.

## Estructura del proyecto
- `modelos/producto.py`: clase Producto (nombre, precio, categoría).
- `modelos/cliente.py`: clase Cliente (nombre, cédula, pedidos).
- `servicios/restaurante.py`: clase Restaurante, administra productos y clientes.
- `main.py`: punto de arranque; crea objetos y muestra la información.

## Cómo ejecutar
Desde la carpeta `restaurante_app`: `python main.py`

## Reflexión
Al desarrollar este proyecto comprendí que modularizar el software es mucho más que ordenar archivos en carpetas. Al separar las clases Producto y Cliente en la carpeta modelos, la clase Restaurante en servicios y dejar el arranque del programa en main.py, cada parte quedó con una función clara. Esto me ayudó a pensar mejor en el problema: los modelos solo guardan los datos, el servicio realiza las operaciones y el archivo principal coordina todo.

Considero que separar responsabilidades es importante porque facilita encontrar y corregir errores. Si algo falla con los pedidos, sé que debo revisar la clase Cliente o el servicio, y no todo el programa. También permite reutilizar el código: por ejemplo, la clase Producto podría usarse en otro sistema sin cambiar nada. Además, si un día se quiere agregar una nueva función, como aplicar descuentos o generar facturas, se puede hacer sin alterar las demás partes.

Por último, aprendí que las importaciones permiten que los archivos se comuniquen entre sí y que un proyecto bien organizado es más fácil de entender, mantener y de compartir con otras personas. En el futuro, aplicar esta forma de trabajo me ayudará a construir programas más ordenados y escalables.
