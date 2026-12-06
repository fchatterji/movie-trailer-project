from pathlib import Path

import pytest

import entertainment_center
import fresh_tomatoes


@pytest.fixture
def opened(monkeypatch):
    calls = []
    monkeypatch.setattr(
        fresh_tomatoes.webbrowser, "open", lambda *args, **kwargs: calls.append(args)
    )
    return calls


def test_default_output_is_next_to_the_script():
    script_dir = Path(entertainment_center.__file__).resolve().parent
    assert entertainment_center.DEFAULT_OUTPUT == script_dir / "fresh_tomatoes.html"


def test_main_writes_page_without_opening_browser(tmp_path, opened, capsys):
    output = tmp_path / "page.html"

    assert entertainment_center.main(["--output", str(output)]) == 0

    page = output.read_text(encoding="utf-8")
    for movie in entertainment_center.movies:
        assert f"<h2>{movie.title}</h2>" in page
    assert opened == []
    assert str(output.resolve()) in capsys.readouterr().out


def test_main_opens_browser_only_with_flag(tmp_path, opened):
    output = tmp_path / "page.html"

    assert entertainment_center.main(["--output", str(output), "--open"]) == 0

    assert opened == [(output.resolve().as_uri(),)]


def test_main_reports_write_errors(tmp_path, opened, capsys):
    blocker = tmp_path / "not-a-folder"
    blocker.write_text("", encoding="utf-8")

    assert entertainment_center.main(["--output", str(blocker / "page.html")]) == 1

    assert "Could not write" in capsys.readouterr().err
    assert opened == []
