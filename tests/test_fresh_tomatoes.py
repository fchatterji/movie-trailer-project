import pytest

import fresh_tomatoes
from media import Movie


def make_movie(title="Toy Story", storyline="Toys come alive.", trailer="https://youtu.be/abc123"):
    return Movie(title, storyline, "https://example.com/poster.jpg", trailer)


@pytest.mark.parametrize(
    ("url", "expected"),
    [
        ("https://www.youtube.com/watch?v=K0eDlFX9GMc", "K0eDlFX9GMc"),
        ("https://www.youtube.com/watch?v=K0eDlFX9GMc&t=30s", "K0eDlFX9GMc"),
        ("https://www.youtube.com/watch?feature=share&v=K0eDlFX9GMc", "K0eDlFX9GMc"),
        ("https://youtu.be/K0eDlFX9GMc", "K0eDlFX9GMc"),
        ("https://youtu.be/K0eDlFX9GMc#t=10", "K0eDlFX9GMc"),
        ("https://example.com/trailer.mp4", None),
    ],
)
def test_extract_youtube_id(url, expected):
    assert fresh_tomatoes.extract_youtube_id(url) == expected


def test_tile_contains_movie_details():
    tiles = fresh_tomatoes.create_movie_tiles_content([make_movie()])

    assert 'data-trailer-youtube-id="abc123"' in tiles
    assert '<img src="https://example.com/poster.jpg" alt="Toy Story"' in tiles
    assert "<h2>Toy Story</h2>" in tiles
    assert '<p class="movie-storyline">Toys come alive.</p>' in tiles


def test_one_tile_per_movie_in_order():
    movies = [make_movie(title="First"), make_movie(title="Second")]

    tiles = fresh_tomatoes.create_movie_tiles_content(movies)

    assert tiles.count('class="col-md-6 col-lg-4 movie-tile') == 2
    assert tiles.index("<h2>First</h2>") < tiles.index("<h2>Second</h2>")


def test_tile_escapes_html_in_text():
    movie = make_movie(title='Tom & "Jerry"', storyline="<script>alert(1)</script>")

    tiles = fresh_tomatoes.create_movie_tiles_content([movie])

    assert "<h2>Tom &amp; &quot;Jerry&quot;</h2>" in tiles
    assert 'alt="Tom &amp; &quot;Jerry&quot;"' in tiles
    assert "<script>alert(1)</script>" not in tiles
    assert "&lt;script&gt;alert(1)&lt;/script&gt;" in tiles


def test_tile_without_youtube_id_has_empty_data_attribute():
    tiles = fresh_tomatoes.create_movie_tiles_content(
        [make_movie(trailer="https://example.com/trailer.mp4")]
    )

    assert 'data-trailer-youtube-id=""' in tiles


def test_rendered_page_is_a_complete_document():
    page = fresh_tomatoes.render_movies_page([make_movie()])

    assert page.lstrip().startswith("<!DOCTYPE html>")
    assert page.rstrip().endswith("</html>")
    assert "<title>Fresh Tomatoes!</title>" in page
    assert "{movie_tiles}" not in page
    assert "<h2>Toy Story</h2>" in page
    assert "http://" not in page


def test_write_movies_page_creates_folders_and_writes_utf8(tmp_path):
    output = tmp_path / "nested" / "page.html"

    path = fresh_tomatoes.write_movies_page([make_movie(title="Amélie")], output)

    assert path == output.resolve()
    assert "<h2>Amélie</h2>" in output.read_text(encoding="utf-8")


def test_open_in_browser_passes_a_file_uri(tmp_path, monkeypatch):
    opened = []
    monkeypatch.setattr(
        fresh_tomatoes.webbrowser, "open", lambda url, new=0: opened.append((url, new))
    )
    page = tmp_path / "page.html"
    page.write_text("<html></html>", encoding="utf-8")

    fresh_tomatoes.open_in_browser(page)

    assert opened == [(page.resolve().as_uri(), 2)]
