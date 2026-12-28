"""Checks how the upstream watch exits, with no network.

scripts/check_upstream_release.py exits 0 when nothing changed, 1 on a finding,
and 2 when a source did not answer.
"""

import http.client
import importlib.util
import urllib.error
from pathlib import Path

import pytest

SCRIPT = Path(__file__).parent.parent / "scripts" / "check_upstream_release.py"


@pytest.fixture
def watch():
    """A fresh copy of the script, so no test sees another's stubs."""
    spec = importlib.util.spec_from_file_location("watch_under_test", SCRIPT)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


@pytest.mark.parametrize(("attention", "code"), [(False, 0), (True, 1)])
def test_a_finished_check(watch, tmp_path, attention, code):
    """A finding exits 1, and none exits 0."""
    watch.check = lambda: (["- A line."], attention)
    report = tmp_path / "report.md"
    assert watch.main(["--report", str(report)]) == code
    assert report.read_text(encoding="utf-8") == "- A line.\n"


def test_a_source_that_does_not_answer(watch, tmp_path):
    """The report says so, and the script exits 2."""

    def refused(*args, **kwargs):
        raise urllib.error.HTTPError("https://x.example", 503, "busy", None, None)

    watch._get = refused
    report = tmp_path / "report.md"
    assert watch.main(["--report", str(report)]) == 2
    assert "check could not finish" in report.read_text(encoding="utf-8")


def test_a_file_that_is_gone_is_not_hidden(watch):
    """An answer that a file is gone still stops the script."""

    def gone():
        raise urllib.error.HTTPError("https://x.example", 404, "gone", None, None)

    watch.check = gone
    with pytest.raises(urllib.error.HTTPError):
        watch.main([])


@pytest.mark.parametrize(
    ("err", "unanswered"),
    [
        (urllib.error.HTTPError("https://x.example", 403, "no", None, None), True),
        (urllib.error.HTTPError("https://x.example", 429, "wait", None, None), True),
        (urllib.error.HTTPError("https://x.example", 503, "busy", None, None), True),
        (urllib.error.URLError(ConnectionRefusedError()), True),
        (TimeoutError(), True),
        (http.client.IncompleteRead(b""), True),
        (urllib.error.HTTPError("https://x.example", 404, "gone", None, None), False),
        (urllib.error.HTTPError("https://x.example", 302, "moved", None, None), False),
        (urllib.error.URLError("refused a redirect"), False),
        (ValueError("another shape"), False),
        (FileNotFoundError("a pinned copy"), False),
    ],
)
def test_which_failures_mean_no_answer(watch, err, unanswered):
    """Only a source that refuses, is busy or breaks off did not answer."""
    assert watch._unanswered(err) is unanswered
