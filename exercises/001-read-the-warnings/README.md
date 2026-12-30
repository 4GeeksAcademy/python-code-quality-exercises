# `001` Read the Warnings

`orders.py` works, but ruff has something to say about it:

```text
$ ruff check exercises/001-read-the-warnings/orders.py --statistics
1	D103	[ ] undocumented-public-function
1	E501	[ ] line-too-long
1	F401	[*] unused-import
1	F841	[ ] unused-variable
1	I001	[*] unsorted-imports
1	N802	[ ] non-lowercase-function-name
```

A code such as `F401` seems difficult, but its letter already tells you something: `F` is a probable error, `N` is a name, and `D`, a docstring.

## 📝 Instructions:

1. Open `orders.py`. Before you run ruff, try to find the line of each warning. Then run it without `--statistics` to check it:

   ```bash
   ruff check exercises/001-read-the-warnings/orders.py
   ```

2. In `LINES`, write the number of the line of each rule.

3. In `SAFE_TO_FIX`, write the codes of the **2** rules that ruff can fix on its own with `--fix`. Ruff marks them with `[*]`.

**Don't change `orders.py`.**

## 📎 Expected result:

```text
Rules found: 6
Ruff can fix: 2
```

## 💡 Hints:

+ After `-->`, ruff writes the file, the line and the column: `orders.py:3:8` is line 3, column 8.

+ Why doesn't ruff fix the unused variable on its own? You'll find the answer in exercise `005`.
