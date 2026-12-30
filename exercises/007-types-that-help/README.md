# `007` Types That Help

Run pyright on this exercise:

```bash
pyright exercises/007-types-that-help/app.py
```

```text
0 errors, 0 warnings, 0 informations
```

It seems perfect, but the program is wrong. It says that Teo has to pay `2.52.52.5`. Pyright can't find it, because **nobody has told it what each function expects**.

## 📝 Instructions:

1. Add type hints to the parameters and to the return value of the three functions:
   - `amounts` is a list of whole numbers
   - `price` is a number with decimals
   - `customer` and `note` are texts, but `note` can also be `None`

2. Run pyright again. Now it finds the mistake in the last lines. Fix it **there**, not in the function.

3. Don't use `Any` or `object`: with them, pyright checks almost nothing.

## 📎 Expected result:

```text
Teo pays 7.5
Iris pays 5.0 (without seeds)
```

And pyright shows `0 errors`.

## 💡 Hints:

+ A list of texts is `list[str]`, and a text that can be missing is `str | None`.

+ `2.52.52.5` is the text `"2.5"` repeated three times. Who passes a text?
