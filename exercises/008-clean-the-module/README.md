# `008` Clean the Module

This is the last module before Monday. It has a bit of everything, and **it does its work well**: the bakery uses it each morning. Bruno has to receive it clean, with the same result.

```text
$ ruff check exercises/008-clean-the-module/app.py --statistics
3	D103	[ ] undocumented-public-function
2	E501	[ ] line-too-long
2	F401	[*] unused-import
...
```

## 📝 Instructions:

Go step by step, and run the program after each one. If something breaks, you know exactly which change did it.

1. **What the tool can fix:** the imports. Read what it changed.

2. **What you have to fix:** the long lines, the names and the variables that nobody reads.
   - `BakingList` will be `baking_list`
   - `Loaves` will be `loaves`

3. **Docstrings** for the functions that don't have one.

4. **Type hints** for the parameters and the results of the functions that don't have them. An order is a `dict[str, str | int]`, as in `parse_order`, which already has its hints.

5. Check it with the two tools:

   ```bash
   ruff check exercises/008-clean-the-module/app.py
   pyright exercises/008-clean-the-module/app.py
   ```

## 📎 Expected result:

The program shows the same as at the beginning:

```text
corn: 4 loaves, 1 tray
rye: 14 loaves, 3 trays
seed: 6 loaves, 1 tray
```

And the tools don't find anything.

## 💡 Hints:

+ If a function returns a text, its type is `str`. If it returns a dictionary with the name of the loaf and a number, it's `dict[str, int]`.

+ If the test says that the result has changed, undo your last step with `Ctrl + Z`.

## 🚀 Do you want more?

Do the same with one of your own programs. This is optional, and nobody evaluates it:

1. Create a branch, and save what the program shows now: `uv run main.py > before.txt`
2. Install the tools with `uv add --dev ruff pyright`, and copy the rules of `ruff.toml` to your project
3. Make one commit for each type of change, such as `style: split long lines` or `docs: add docstrings to the report module`. Bruno can read a history like that
4. Save the new result with `uv run main.py > after.txt`, and compare it with `git diff --no-index before.txt after.txt`. If it shows nothing, you haven't changed what the program does
