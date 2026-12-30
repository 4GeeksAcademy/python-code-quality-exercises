import ast
import importlib.util
import subprocess
import sys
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


@pytest.mark.it("No line should have more than 88 characters")
def test_length():
    check_rules("E501")


@pytest.mark.it("The lines shouldn't be split with a backslash")
def test_backslash():
    for number, line in enumerate(source().splitlines(), 1):
        assert not line.rstrip().endswith("\\"), f"Line {number} ends with \\. Use parentheses"


@pytest.mark.it("total should use at least one variable with a name")
def test_variable():
    function = next(node for node in ast.walk(ast.parse(source())) if getattr(node, "name", "") == "total")
    assert any(isinstance(node, (ast.Assign, ast.AnnAssign)) for node in ast.walk(function)), (
        "The calculation has several steps. Give a name to one of them"
    )


@pytest.mark.it("The prices, the total and the message should be the same as before")
def test_same():
    assert load("PRICES") == {
        "white loaf": 1.8,
        "rye loaf": 2.6,
        "corn loaf": 2.4,
        "seed loaf": 3.0,
        "olive loaf": 3.2,
        "raisin loaf": 3.1,
    }
    assert load("total")([("white loaf", 8), ("corn loaf", 4)], 0.1) == 21.6
    assert load("total")([("rye loaf", 10)], 0.5) == 13.0
    assert load("total")([("rye loaf", 9)], 0.5) == 23.4
    assert load("ready_message")("Iris", 2, "14:30") == (
        "Hello, Iris. Your order is ready: 2 loaves. You can pick it up until 14:30, at the counter of the shop."
    )


@pytest.mark.it("The warnings shouldn't be silenced")
def test_not_silenced():
    for comment in ("noqa", "type: ignore", "pyright:", "ruff:"):
        assert comment not in source(), f"Remove '{comment}' and fix the code"
