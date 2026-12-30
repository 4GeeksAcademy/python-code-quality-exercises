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


@pytest.mark.it("There shouldn't be variables that nobody reads")
def test_unused():
    check_rules("F")


@pytest.mark.it("close_day should still save each order")
def test_saves():
    close_day = load("close_day")
    summary = close_day([{"customer": "Ana", "loaves": 2}, {"customer": "Leo", "loaves": 5}])
    saved = sys.modules["student_app"].saved_orders
    assert [order["customer"] for order in saved] == ["Ana", "Leo"], (
        "The orders aren't saved. Which line did you delete?"
    )
    assert summary == "2 orders, 7 loaves"


@pytest.mark.it("The function that nobody calls shouldn't be there")
def test_function():
    assert "old_total" not in source(), "old_total still appears"


@pytest.mark.it("There shouldn't be old code in comments, or lines that never run")
def test_dead():
    assert "DEBUG" not in source(), "There is still old code inside a comment"
    assert "The day is closed" not in source(), "Can a line after the return run?"


@pytest.mark.it("The warnings shouldn't be silenced")
def test_not_silenced():
    for comment in ("noqa", "type: ignore", "pyright:", "ruff:"):
        assert comment not in source(), f"Remove '{comment}' and fix the code"
