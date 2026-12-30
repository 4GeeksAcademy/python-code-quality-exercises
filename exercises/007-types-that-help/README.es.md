# `007` Tipos que ayudan

Ejecuta pyright en este ejercicio:

```bash
pyright exercises/007-types-that-help/app.py
```

```text
0 errors, 0 warnings, 0 informations
```

Parece perfecto, pero el programa está mal. Dice que Teo tiene que pagar `2.52.52.5`. Pyright no puede encontrarlo, porque **nadie le ha dicho qué espera cada función**.

## 📝 Instrucciones:

1. Añade type hints a los parámetros y al valor de retorno de las tres funciones:
   - `amounts` es una lista de números enteros
   - `price` es un número con decimales
   - `customer` y `note` son textos, pero `note` también puede ser `None`

2. Ejecuta pyright otra vez. Ahora encuentra el error en las últimas líneas. Arréglalo **ahí**, no en la función.

3. No uses `Any` ni `object`: con ellos, pyright no comprueba casi nada.

## 📎 Resultado esperado:

```text
Teo pays 7.5
Iris pays 5.0 (without seeds)
```

Y pyright muestra `0 errors`.

## 💡 Pistas:

+ Una lista de textos es `list[str]`, y un texto que puede faltar es `str | None`.

+ `2.52.52.5` es el texto `"2.5"` repetido tres veces. ¿Quién pasa un texto?
