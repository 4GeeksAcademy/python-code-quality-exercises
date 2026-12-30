# `000` Welcome to Python Code Quality

We are very excited to have you here! 🎉

The program of a small bakery works. It adds up the orders, applies the discounts and writes the list for the oven. Next Monday, Bruno joins the team and will continue it. Nobody will be there to answer his questions, and he has only asked for this:

> "I can read code that I didn't write. What I can't do is guess.
>
> I want each function to tell me **what it does** before I read how it does it. I want all the files to follow **the same rules**. And please, clean the code, but **don't change what it does**."

You will use two tools that professional teams run on every change:

| Tool | What it does |
| ---- | ------------ |
| **ruff** | Reads the code and tells you what doesn't follow the rules: unused imports, names, long lines, missing docstrings |
| **pyright** | Checks the types: for example, that you don't pass a text to a function that expects a number |

They're already installed, and the file `ruff.toml` has the rules of these exercises:

| Rules | What they check |
| ----- | --------------- |
| `E` | Style: spaces and lines of more than 88 characters |
| `F` | Probable errors: names that don't exist, and imports and variables that nobody uses |
| `I` | The order of the imports |
| `N` | Names: `snake_case` for functions and `PascalCase` for classes |
| `D` | Docstrings. `D100` and `D104` are ignored, so the modules don't need one |

## What will you practice?

| Exercises | What you practice |
| --------- | ----------------- |
| `001` | Read what ruff tells you |
| `002-005` | Clean imports, lines, names and what nobody uses |
| `006` | Write docstrings that say something |
| `007` | Add types that pyright can check |
| `008` | Clean a whole module without changing its result |

## How to work on each exercise

1. Read the instructions and look at the expected result.
2. Run the tool in the terminal, in the main folder of the exercises. For example:

   ```bash
   ruff check exercises/002-tidy-imports/app.py
   ```

3. Change `app.py`. Then click **Run** to see that the program still does the same.
4. Click **Test** and iterate until every test passes.

The code of each rule is its best search term: `ruff rule E501` explains it, with an example.

⚠️ **IMPORTANT:** Don't silence a warning with `# noqa` or `# type: ignore`. The tests look for them.

Write the changes yourself. You can use AI to ask questions, such as what a rule means, but don't ask it to fix the code or to write the docstrings for you.

Click **Next →** in the top right corner when you are ready.
