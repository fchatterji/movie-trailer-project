# Movie Trailer Project

Python script that writes a static "Fresh Tomatoes" HTML page of movie posters that play their
YouTube trailers in a Bootstrap 3 modal. Python 3.12+, standard library only; uv for dev tools.

## Commands
- Install: `uv sync` (pytest and ruff, locked in `uv.lock`; Python 3.12 from `.python-version`)
- Run: `uv run python entertainment_center.py` writes `fresh_tomatoes.html` next to the script.
  `-o PATH` writes elsewhere. `--open` opens a browser: never pass it.
- Test: `uv run pytest`
- Lint / format: `uv run ruff check` and `uv run ruff format` (config in `pyproject.toml`, line
  length 100). No build step. CI runs sync → ruff check → ruff format --check → pytest.

## Architecture
- `entertainment_center.py`: the hard-coded `movies` list (module level) and `main(argv)`
  (argparse: `--output`, `--open`; returns an exit code, reports `OSError` on write).
- `media.py`: `Movie(title, storyline, poster_image_url, trailer_youtube_url)`, plain data.
- `fresh_tomatoes.py`: three HTML template strings (`main_page_head`, `main_page_content`,
  `movie_tile_content`) filled with `str.format`; `extract_youtube_id` → `create_movie_tiles_content`
  → `render_movies_page` → `write_movies_page` (UTF-8, returns the absolute path);
  `open_in_browser` uses `Path.as_uri()`.
- The page's JavaScript (in `main_page_head`) builds the YouTube embed iframe from each tile's
  `data-trailer-youtube-id` on click.

## Conventions
- Ruff-formatted. E501 is ignored in `fresh_tomatoes.py` only, for the HTML template lines.
- Anything inserted into the templates goes through `html.escape`.
- Templates use `str.format`, so literal braces in new CSS/JS must be doubled (`{{ }}`)
  in `main_page_content` and `movie_tile_content` (`main_page_head` is not formatted).
- Tests live in `tests/` and patch `fresh_tomatoes.webbrowser.open`; use `tmp_path` for output.

## Rules
- Never open a browser: don't run with `--open`, and tests must not open one.
- Keep the page's look (Bootstrap 3 layout, tiles, modal) unchanged.
- Don't commit the generated `fresh_tomatoes.html`.
- Keep it standard library only at runtime.
- Public repo. Commit on the default branch (`master`) and push.
