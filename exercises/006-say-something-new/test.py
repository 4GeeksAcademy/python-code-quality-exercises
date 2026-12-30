import importlib.util
import re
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


FUNCTIONS = ["find_order", "split_in_trays", "discount"]
SPECIAL = {
    "find_order": (
        r"\b(none|nothing|no orders?|doesn't|isn't|not found)\b",
        "What does it return when the customer has no orders?",
    ),
    "split_in_trays": (
        r"\b(last|rest|remaining|fewer|less|smaller|up to|at most|incomplete)\b",
        "What happens with the last tray?",
    ),
    "discount": (
        r"\b(10|ten|0|zero)\b",
        "From how many loaves is there a discount, and what does it return below that?",
    ),
}
SMALL_WORDS = {"a", "an", "the", "of", "in", "to", "and", "or", "for", "is", "it", "its", "this", "that", "with"}
each = pytest.mark.parametrize("name", FUNCTIONS)


def docstring(name):
    text = load(name).__doc__
    assert text and text.strip(), f"{name} doesn't have a docstring"
    return text.lower()


@pytest.mark.it("ruff shouldn't have anything to say about the docstrings")
def test_ruff():
    check_rules("D", "--ignore", "D100,D104")


@pytest.mark.it("Each docstring should say something that the name doesn't")
@each
def test_new_words(name):
    words = set(re.findall(r"[a-z0-9%]+", docstring(name)))
    new = words - set(name.split("_")) - SMALL_WORDS
    assert len(new) >= 4, f"{name}: Bruno had already read that in the name"


@pytest.mark.it("Each docstring should explain the special case")
@each
def test_special(name):
    pattern, question = SPECIAL[name]
    assert re.search(pattern, docstring(name)), f"{name}: {question}"


@pytest.mark.it("The functions should still do the same")
def test_same():
    orders = [{"customer": "Ana", "loaves": 1}]
    assert load("find_order")(orders, "Ana") == orders[0]
    assert load("find_order")(orders, "Leo") is None
    assert load("split_in_trays")([1, 2, 3], 2) == [[1, 2], [3]]
    assert [load("discount")(30, loaves) for loaves in (9, 10)] == [0, 3.0]


@pytest.mark.it("The warnings shouldn't be silenced")
def test_not_silenced():
    for comment in ("noqa", "type: ignore", "pyright:", "ruff:"):
        assert comment not in source(), f"Remove '{comment}' and fix the code"
