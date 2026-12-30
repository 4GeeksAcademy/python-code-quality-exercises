# `001` Lee los avisos

`orders.py` funciona, pero ruff tiene algo que decir:

```text
$ ruff check exercises/001-read-the-warnings/orders.py --statistics
1	D103	[ ] undocumented-public-function
1	E501	[ ] line-too-long
1	F401	[*] unused-import
1	F841	[ ] unused-variable
1	I001	[*] unsorted-imports
1	N802	[ ] non-lowercase-function-name
```

Un código como `F401` parece difícil, pero su letra ya te dice algo: `F` es un error probable, `N` es un nombre y `D`, un docstring.

## 📝 Instrucciones:

1. Abre `orders.py`. Antes de ejecutar ruff, intenta encontrar la línea de cada aviso. Después ejecútalo sin `--statistics` para comprobarlo:

   ```bash
   ruff check exercises/001-read-the-warnings/orders.py
   ```

2. En `LINES`, escribe el número de línea de cada regla.

3. En `SAFE_TO_FIX`, escribe los códigos de las **2** reglas que ruff puede arreglar por su cuenta con `--fix`. Ruff las marca con `[*]`.

**No cambies `orders.py`.**

## 📎 Resultado esperado:

```text
Rules found: 6
Ruff can fix: 2
```

## 💡 Pistas:

+ Después de `-->`, ruff escribe el archivo, la línea y la columna: `orders.py:3:8` es la línea 3, columna 8.

+ ¿Por qué ruff no arregla por su cuenta la variable sin usar? Encontrarás la respuesta en el ejercicio `005`.
