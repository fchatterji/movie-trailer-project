# Movie Trailer Project

A Python script that turns a list of movies into a static HTML page of posters that play their YouTube trailers when clicked.

## Status
Done. A 2016 Udacity Full Stack Nanodegree exercise, revived in 2026: runs on Python 3.12+, with tests and CI.

## Quick start
```powershell
uv sync
uv run python entertainment_center.py          # writes fresh_tomatoes.html next to the script
uv run python entertainment_center.py --open   # same, then opens it in the default browser
```
Plain `python entertainment_center.py` also works: the script uses only the standard library.

## Usage
- `python entertainment_center.py` writes `fresh_tomatoes.html` in the project folder,
  whatever the current directory, and prints its path. It does not open a browser.
- `--open` opens the page in the default browser (new tab if possible).
- `-o PATH` / `--output PATH` writes the page somewhere else (parent folders are created).

The page loads Bootstrap 3.1, jQuery 1.10 and the posters and trailers from the web, so it
needs an internet connection to display properly.

To add or remove a movie, edit `entertainment_center.py`: create a `media.Movie` with a title,
storyline, poster URL and YouTube trailer URL (`youtube.com/watch?v=...` or `youtu.be/...`),
then add it to the `movies` list.

```python
million_dollar_baby = media.Movie(
    "Million Dollar Baby",
    "A determined woman works with a hardened boxing trainer to become a professional.",
    "https://upload.wikimedia.org/wikipedia/en/d/d3/Million_Dollar_Baby_poster.jpg",
    "https://www.youtube.com/watch?v=5_RsHRmIRBY",
)
```

## Project structure
```
entertainment_center.py   the movie list and the command line (main)
media.py                  Movie class: title, storyline, poster URL, trailer URL
fresh_tomatoes.py         HTML templates, page rendering, writing and opening the page
tests/                    pytest tests for the model, page generation and command line
pyproject.toml, uv.lock   project metadata, dev tools (pytest, ruff), lock file
```

## Development
```powershell
uv run pytest                                 # tests
uv run ruff check; uv run ruff format --check  # lint and format
```
Tests cover YouTube ID parsing, tile content and HTML escaping, the full page, writing the
file, and that a browser only opens with `--open` (tests never open one). CI
(`.github/workflows/ci.yml`) runs sync, ruff check, ruff format --check and pytest on push
and pull requests to `master`.

## Notes
- The default branch is `master`.
- `fresh_tomatoes.html` is generated and gitignored; it used to be committed.
- What changed in the 2026 revival: the code already ran on Python 3, but it always opened a
  browser and wrote the page to the current directory with a malformed `file://` URL on
  Windows. It now writes to a fixed path, opens a browser only with `--open`, writes UTF-8,
  and HTML-escapes movie text. jQuery and the YouTube embed now load over HTTPS. The unused
  `Movie.show_trailer` (which only opened a browser) was removed.
- Links checked in December 2026: the original Toy Story trailer (`KYz2wyBy3kc`) was gone and
  was replaced with the official Disney+ trailer. The other trailers, the four Wikipedia
  posters, the Bootstrap and jQuery CDN files and the modal close icon all still load.
