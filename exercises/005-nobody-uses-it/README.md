# `005` Nobody Uses It

Code that nobody uses still costs something. Bruno reads it, tries to understand it and is afraid to delete it.

Ruff finds a part of it: `F841` is a variable that nobody reads. Other things you find yourself: a function that nobody calls, lines after a `return`, or old code inside a comment. Git keeps the history, so you don't have to keep it in the file.

But be careful: **a variable that nobody reads can hide a call that does something.**

## 📝 Instructions:

1. Run ruff:

   ```bash
   ruff check exercises/005-nobody-uses-it/app.py
   ```

2. Clean the two variables that nobody reads. In one of them the whole line is useless. In the other one, the call has to stay.

3. Delete the function `old_total`, the line that never runs and the code that is inside a comment.

## 📎 Expected result:

```text
Saved: Teo
Saved: Iris
2 orders, 9 loaves
```

## 💡 Hints:

+ Before you delete the variable of a call, ask yourself: what does the function do, apart from returning a value?

+ That's why ruff doesn't fix `F841` on its own unless you add `--unsafe-fixes`. A tool can't always know what you need.
