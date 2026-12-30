# `006` Say Something New

This docstring is right, and it's useless:

```python
def average_loaves(orders):
    """Average loaves."""
```

Bruno had already read that in the name. This one answers what he would ask:

```python
def average_loaves(orders):
    """Return the average of loaves for each order, or 0 if there are no orders."""
```

A useful docstring says what the function returns, and **what happens in the special cases**.

## 📝 Instructions:

1. Read the three functions, and write a docstring for each one. As they're part of the code, write them in English.

2. Say what each function returns, and what happens in its special case:
   - `find_order`, when the order doesn't exist
   - `split_in_trays`, with the last tray
   - `discount`, when it isn't applied

3. Don't change the code.

## 📎 Expected result:

`ruff check exercises/006-say-something-new/app.py` shows:

```text
All checks passed!
```

## 💡 Hints:

+ Begin with a verb: `Return`, `Save`, `Send`. The first line ends with a period.

+ Cover the code with your hand and read only the docstring. Could you use the function?

+ If you can't explain a function in one or two sentences, it probably does two things.
