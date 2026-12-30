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


@pytest.mark.it("The names should follow the rules")
def test_names():
    check_rules("N,F821")


@pytest.mark.it("The class should be called OrderLine, with unit_price and total_price")
def test_class():
    line = load("OrderLine")(name="Corn", amount=2, unit_price=2.4)
    assert hasattr(line, "total_price"), "The method needs the same words, in snake_case"
    assert line.total_price() == 4.8


@pytest.mark.it("read_line should still read the keys of the file")
def test_read():
    line = load("read_line")({"loafName": "seed", "amount": 4, "unitPrice": 3.0})
    assert (line.name, line.amount, line.unit_price) == ("Seed", 4, 3.0)


@pytest.mark.it("The warnings shouldn't be silenced")
def test_not_silenced():
    for comment in ("noqa", "type: ignore", "pyright:", "ruff:"):
        assert comment not in source(), f"Remove '{comment}' and fix the code"
