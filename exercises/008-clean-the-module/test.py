import ast
import importlib.util
import json
import subprocess
import sys
import tempfile
from pathlib import Path

import pytest

HERE = Path(__file__).parent


def load(name):
    """Load one name from the student's app.py."""
    spec = importlib.util.spec_from_file_location("student_app", HERE / "app.py")
    module = importlib.util.module_from_spec(spec)
    sys.modules["student_app"] = module
    try:
        spec.loader.exec_module(module)
    except Exception as error:
        pytest.fail(f"app.py stops with {type(error).__name__}: {error}")
    assert hasattr(module, name), f"app.py needs something called {name}"
    return getattr(module, name)


def source():
    """Return the text of app.py."""
    return (HERE / "app.py").read_text(encoding="utf-8")


def run_ruff(rules, file_name, *options):
    """Run ruff on a file with its normal configuration, and return what it shows."""
    command = [sys.executable, "-m", "ruff", "check", "--isolated", "--no-cache", "--select", rules]
    command += ["--config", "lint.pydocstyle.convention='google'", *options, file_name]
    result = subprocess.run(command, cwd=HERE, capture_output=True, text=True, encoding="utf-8")
    assert result.returncode in (0, 1), f"ruff can't run: {result.stderr.strip()}"
    return result.stdout


def check_rules(rules, *options):
    """Fail with the first warnings of app.py, if there are any."""
    output = run_ruff(rules, "app.py", "--output-format", "concise", *options)
    warnings = [line for line in output.splitlines() if line.startswith("app.py:")]
    assert not warnings, "ruff still finds: " + " / ".join(warnings[:3])


def run_pyright(code):
    """Return the line and the message of each error that pyright finds in this code."""
    with tempfile.TemporaryDirectory() as folder:
        path = Path(folder) / "checked.py"
        path.write_text(code, encoding="utf-8")
        command = [sys.executable, "-m", "pyright", "--outputjson", "--pythonpath", sys.executable, str(path)]
        result = subprocess.run(command, cwd=folder, capture_output=True, text=True, encoding="utf-8")
    start = result.stdout.find("{")
    assert start >= 0, f"pyright can't run: {result.stderr.strip()[-300:]}"
    rows = json.loads(result.stdout[start:])["generalDiagnostics"]
    return [(row["range"]["start"]["line"] + 1, row["message"]) for row in rows if row["severity"] == "error"]


@pytest.mark.it("ruff should show 'All checks passed!'")
def test_ruff():
    check_rules("E,F,I,N,D", "--ignore", "D100,D104")


@pytest.mark.it("All the functions should have type hints, without Any or object")
def test_hints():
    for function in [node for node in ast.parse(source()).body if isinstance(node, ast.FunctionDef)]:
        for argument in function.args.args:
            assert argument.annotation, f"{function.name}: '{argument.arg}' doesn't have a type"
            assert ast.unparse(argument.annotation) not in ("Any", "object"), (
                f"{function.name}: that type accepts anything"
            )
        assert function.returns, f"{function.name}: the type of the result is missing"


@pytest.mark.it("pyright should show 0 errors")
def test_pyright():
    errors = run_pyright(source())
    assert not errors, f"Line {errors[0][0]}: {errors[0][1]}"


@pytest.mark.it("The program should show the same as at the beginning")
def test_output(capsys):
    load("ORDERS")
    assert capsys.readouterr().out.strip() == (
        "corn: 4 loaves, 1 tray\nrye: 14 loaves, 3 trays\nseed: 6 loaves, 1 tray"
    )


@pytest.mark.it("The functions should do the same with other orders")
def test_same():
    assert load("baking_list")(["Ana;olive;13", "Leo;corn;1"]) == "corn: 1 loaves, 1 tray\nolive: 13 loaves, 3 trays"
    assert load("count_loaves")([{"loaf": "rye", "amount": 2}, {"loaf": "rye", "amount": 3}]) == {"rye": 5}


@pytest.mark.it("The warnings shouldn't be silenced")
def test_not_silenced():
    for comment in ("noqa", "type: ignore", "pyright:", "ruff:"):
        assert comment not in source(), f"Remove '{comment}' and fix the code"
