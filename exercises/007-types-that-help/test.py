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


FUNCTIONS = ["total_loaves", "total_price", "ticket"]
# Each line has a mistake that pyright can only find with good type hints
MISTAKES = """
total_loaves(["1", "2"])
total_price([1, 2], "2.5")
ticket(5, 2.5)
ticket("Teo", 2.5, 7)
total_loaves([1]).upper()
total_price([1], 2.5).upper()
ticket("Teo", 2.5) + 1
"""


@pytest.mark.it("The functions should have type hints in all their parameters and in their result")
@pytest.mark.parametrize("name", FUNCTIONS)
def test_hints(name):
    function = next((node for node in ast.parse(source()).body if getattr(node, "name", "") == name), None)
    assert function, f"{name} isn't there"
    for argument in function.args.args:
        assert argument.annotation, f"{name}: '{argument.arg}' doesn't have a type"
    assert function.returns, f"{name}: the type of the result is missing"


@pytest.mark.it("pyright should show 0 errors")
def test_pyright():
    errors = run_pyright(source())
    assert not errors, f"Line {errors[0][0]}: {errors[0][1]}"


@pytest.mark.it("The type hints should let pyright find mistakes")
def test_help():
    code = source().rstrip() + "\n"
    first = len(code.splitlines()) + 1
    found = {line for line, _ in run_pyright(code + MISTAKES.lstrip())}
    for number, mistake in enumerate(MISTAKES.strip().splitlines()):
        assert first + number in found, f"pyright doesn't see anything wrong in: {mistake}. Which type is too open?"


@pytest.mark.it("The functions should still do the same")
def test_same():
    assert load("total_loaves")([1, 2, 3]) == 6
    assert load("total_price")([1, 2], 2.0) == 6.0
    assert load("ticket")("Ana", 4.0) == "Ana pays 4.0"
    assert load("ticket")("Ana", 4.0, "sliced") == "Ana pays 4.0 (sliced)"


@pytest.mark.it("The first ticket should have the right price")
def test_first(capsys):
    load("ticket")
    lines = capsys.readouterr().out.splitlines()
    assert lines and lines[0].startswith("Teo pays 7.5"), "Teo has 3 loaves of 2.5"


@pytest.mark.it("The warnings shouldn't be silenced")
def test_not_silenced():
    for comment in ("noqa", "type: ignore", "pyright:", "ruff:"):
        assert comment not in source(), f"Remove '{comment}' and fix the code"
