# `002` Tidy Imports

The imports are the first thing that Bruno reads. They tell him what the module needs. If one of them isn't used, he looks for something that doesn't exist.

The usual order has groups separated by an empty line: first, the standard library of Python, and then, the libraries that you install. Inside each group, they go in order.

## 📝 Instructions:

1. Remove the imports that nobody uses.

2. Put the rest in order, one module in each line.

3. Do it **by hand** first. Then look at what ruff would do, without changing the file:

   ```bash
   ruff check exercises/002-tidy-imports/app.py --select I,F401 --diff
   ```

## 📎 Expected result:

```text
Opening day: 2027-03-01
Trays: 4
```

The program shows the same as before.

## 💡 Hints:

+ Before you delete an import, search for its name in the rest of the file.

+ Ruff puts the lines `import ...` before the lines `from ... import ...`, unless the project says something else.
