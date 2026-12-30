# `000` Te damos la bienvenida a Calidad de código en Python

¡Nos entusiasma mucho tenerte aquí! 🎉

El programa de una pequeña panadería funciona. Suma los pedidos, aplica los descuentos y escribe la lista para el horno. El próximo lunes, Bruno se incorpora al equipo y lo continuará. Nadie estará allí para responder a sus preguntas, y solo ha pedido esto:

> "Puedo leer código que no he escrito yo. Lo que no puedo hacer es adivinar.
>
> Quiero que cada función me diga **qué hace** antes de leer cómo lo hace. Quiero que todos los archivos sigan **las mismas reglas**. Y por favor, limpiad el código, pero **no cambiéis lo que hace**."

Vas a usar dos herramientas que los equipos profesionales ejecutan en cada cambio:

| Herramienta | Qué hace |
| ----------- | -------- |
| **ruff** | Lee el código y te dice qué no sigue las reglas: imports sin usar, nombres, líneas largas, docstrings que faltan |
| **pyright** | Comprueba los tipos: por ejemplo, que no pasas un texto a una función que espera un número |

Ya están instaladas, y el archivo `ruff.toml` tiene las reglas de estos ejercicios:

| Reglas | Qué comprueban |
| ------ | -------------- |
| `E` | Estilo: espacios y líneas de más de 88 caracteres |
| `F` | Errores probables: nombres que no existen, e imports y variables que nadie usa |
| `I` | El orden de los imports |
| `N` | Nombres: `snake_case` para funciones y `PascalCase` para clases |
| `D` | Docstrings. `D100` y `D104` se ignoran, así que los módulos no necesitan uno |

## ¿Qué vas a practicar?

| Ejercicios | Qué practicas |
| ---------- | ------------- |
| `001` | Leer lo que te dice ruff |
| `002-005` | Limpiar imports, líneas, nombres y lo que nadie usa |
| `006` | Escribir docstrings que digan algo |
| `007` | Añadir tipos que pyright pueda comprobar |
| `008` | Limpiar un módulo entero sin cambiar su resultado |

## Cómo trabajar cada ejercicio

1. Lee las instrucciones y mira el resultado esperado.
2. Ejecuta la herramienta en la terminal, en la carpeta principal de los ejercicios. Por ejemplo:

   ```bash
   ruff check exercises/002-tidy-imports/app.py
   ```

3. Cambia `app.py`. Después haz clic en **Run** para ver que el programa sigue haciendo lo mismo.
4. Haz clic en **Test** y repite hasta que pasen todos los tests.

El código de cada regla es su mejor término de búsqueda: `ruff rule E501` la explica, con un ejemplo.

⚠️ **IMPORTANTE:** No silencies un aviso con `# noqa` ni con `# type: ignore`. Los tests los buscan.

Escribe tú los cambios. Puedes usar IA para hacer preguntas, como qué significa una regla, pero no le pidas que arregle el código ni que escriba los docstrings por ti.

Haz clic en **Next →** en la esquina superior derecha cuando quieras empezar.
