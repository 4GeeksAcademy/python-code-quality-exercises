# `008` Limpia el módulo

Este es el último módulo antes del lunes. Tiene un poco de todo y **hace bien su trabajo**: la panadería lo usa cada mañana. Bruno tiene que recibirlo limpio y con el mismo resultado.

```text
$ ruff check exercises/008-clean-the-module/app.py --statistics
3	D103	[ ] undocumented-public-function
2	E501	[ ] line-too-long
2	F401	[*] unused-import
...
```

## 📝 Instrucciones:

Ve paso a paso y ejecuta el programa después de cada uno. Si algo se rompe, sabrás exactamente qué cambio lo hizo.

1. **Lo que puede arreglar la herramienta:** los imports. Lee lo que ha cambiado.

2. **Lo que tienes que arreglar tú:** las líneas largas, los nombres y las variables que nadie lee.
   - `BakingList` será `baking_list`
   - `Loaves` será `loaves`

3. **Docstrings** para las funciones que no tienen.

4. **Type hints** para los parámetros y los resultados de las funciones que no los tienen. Un pedido es un `dict[str, str | int]`, como en `parse_order`, que ya los tiene escritos.

5. Compruébalo con las dos herramientas:

   ```bash
   ruff check exercises/008-clean-the-module/app.py
   pyright exercises/008-clean-the-module/app.py
   ```

## 📎 Resultado esperado:

El programa muestra lo mismo que al principio:

```text
corn: 4 loaves, 1 tray
rye: 14 loaves, 3 trays
seed: 6 loaves, 1 tray
```

Y las herramientas no encuentran nada.

## 💡 Pistas:

+ Si una función devuelve un texto, su tipo es `str`. Si devuelve un diccionario con el nombre del pan y un número, es `dict[str, int]`.

+ Si el test dice que el resultado ha cambiado, deshaz tu último paso con `Ctrl + Z`.

## 🚀 ¿Quieres más?

Haz lo mismo con uno de tus programas. Es opcional, y nadie lo evalúa:

1. Crea una rama y guarda lo que muestra ahora el programa: `uv run main.py > before.txt`
2. Instala las herramientas con `uv add --dev ruff pyright` y copia las reglas de `ruff.toml` a tu proyecto
3. Haz un commit para cada tipo de cambio, como `style: split long lines` o `docs: add docstrings to the report module`. Bruno puede leer una historia así
4. Guarda el resultado nuevo con `uv run main.py > after.txt` y compáralo con `git diff --no-index before.txt after.txt`. Si no muestra nada, no has cambiado lo que hace el programa
