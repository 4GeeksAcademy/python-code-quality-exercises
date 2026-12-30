# `006` Di algo nuevo

Este docstring es correcto y no sirve para nada:

```python
def average_loaves(orders):
    """Average loaves."""
```

Bruno ya lo había leído en el nombre. Este responde a lo que preguntaría:

```python
def average_loaves(orders):
    """Return the average of loaves for each order, or 0 if there are no orders."""
```

Un docstring útil dice qué devuelve la función y **qué pasa en los casos especiales**.

## 📝 Instrucciones:

1. Lee las tres funciones y escribe un docstring para cada una. Como son parte del código, escríbelos en inglés.

2. Di qué devuelve cada función y qué pasa en su caso especial:
   - `find_order`, cuando el pedido no existe
   - `split_in_trays`, con la última bandeja
   - `discount`, cuando no se aplica

3. No cambies el código.

## 📎 Resultado esperado:

`ruff check exercises/006-say-something-new/app.py` muestra:

```text
All checks passed!
```

## 💡 Pistas:

+ Empieza con un verbo: `Return`, `Save`, `Send`. La primera línea termina con un punto.

+ Tapa el código con la mano y lee solo el docstring. ¿Podrías usar la función?

+ Si no puedes explicar una función en una o dos frases, probablemente hace dos cosas.
