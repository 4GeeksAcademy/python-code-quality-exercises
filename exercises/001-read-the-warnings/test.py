import importlib.util
import json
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


QUESTIONS = {
    "D103": "which function doesn't explain what it does?",
    "E501": "which line has more than 88 characters?",
    "F401": "which module is imported and never used?",
    "F841": "which variable receives a value that nobody reads?",
    "I001": "where does the block of imports begin?",
    "N802": "which function isn't in snake_case?",
}


def warnings():
    """Ask ruff for the real answers."""
    output = run_ruff("E,F,I,N,D", "orders.py", "--ignore", "D100,D104", "--output-format", "json")
    return {row["code"]: row for row in json.loads(output)}


@pytest.mark.it("LINES should have the line of each warning")
@pytest.mark.parametrize("code", list(QUESTIONS))
def test_lines(code):
    row = warnings().get(code)
    assert row, f"{code} doesn't appear any more. Undo your changes in orders.py"
    assert load("LINES").get(code) == row["location"]["row"], f"{code}: {QUESTIONS[code]}"


@pytest.mark.it("SAFE_TO_FIX should have the rules that ruff fixes on its own")
def test_fix():
    safe = {code for code, row in warnings().items() if row["fix"] and row["fix"]["applicability"] == "safe"}
    assert set(load("SAFE_TO_FIX")) == safe, "Look for the warnings that have [*] in the output of ruff"
