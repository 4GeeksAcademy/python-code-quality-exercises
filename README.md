<!-- hide -->

# 🐍 Python Code Quality at 4Geeks Academy

> By [@ehiber](https://github.com/ehiber) and [other contributors](https://github.com/4GeeksAcademy/python-code-quality-exercises/graphs/contributors) at [4Geeks Academy](https://4geeks.com/)

_Estas instrucciones también están disponibles en [Español](https://github.com/4GeeksAcademy/python-code-quality-exercises/blob/main/README.es.md) :es:_

<!-- endhide -->

### 8 auto-graded exercises

Your program works, and next Monday another person will continue it. Learn to clean the code with ruff and pyright without changing what it does.

## What will you practice?

| Exercises | What you practice |
| --------- | ----------------- |
| `001` | Read what ruff tells you |
| `002-005` | Clean imports, lines, names and what nobody uses |
| `006` | Write docstrings that say something |
| `007` | Add types that pyright can check |
| `008` | Clean a whole module without changing its result |

- **Difficulty:** intermediate
- **Duration:** about 3 hours
- **Before you start:** you need functions, classes, lists and dictionaries, and to know what a type hint is.

You don't need a key: the exercises don't call any model.

<!-- hide -->

## One-click installation (recommended)

Open in [Codespaces](https://codespaces.new/?repo=4GeeksAcademy/python-code-quality-exercises).

> Once VS Code is open, LearnPack should start automatically. If it doesn't, run `learnpack start` in the terminal.

## Local installation

1. Make sure you have [Node.js](https://nodejs.org) 18+ and [Python](https://www.python.org) 3.15+ installed.

2. Install LearnPack, the Python plugin and the testing tools:

```bash
npm i @learnpack/learnpack -g && learnpack plugins:install @learnpack/python
pip3 install pytest==9.2.0 pytest-testdox==3.1.0 mock ruff==0.17.8 pyright==1.1.414
```

3. Clone this repository and start the exercises:

```bash
git clone https://github.com/4GeeksAcademy/python-code-quality-exercises.git
cd python-code-quality-exercises
learnpack start
```

<!-- endhide -->

## How are the exercises organized?

Each exercise folder contains:

1. `README.md` / `README.es.md`: the instructions (English / Spanish).
2. `app.py`: the starter code. You write your answer here.
3. `orders.py` in the exercise `001`: the code that you review. Don't change it.
4. `test.py`: the automatic grading tests. You don't need to open it, but you can read it if you are stuck.

Click **Run** to execute your `app.py` and **Test** to grade it.

## Contributors

Thanks to [every contributor](https://github.com/4GeeksAcademy/python-code-quality-exercises/graphs/contributors). Found a typo or a bug? [Open an issue](https://github.com/4GeeksAcademy/python-code-quality-exercises/issues/new).
