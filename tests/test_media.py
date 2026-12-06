import entertainment_center
from media import Movie


def test_movie_keeps_its_attributes():
    movie = Movie(
        "Lagaan",
        "A village stakes its future on a game of cricket.",
        "https://example.com/lagaan.jpg",
        "https://www.youtube.com/watch?v=oSIGQ0YkFxs",
    )

    assert movie.title == "Lagaan"
    assert movie.storyline == "A village stakes its future on a game of cricket."
    assert movie.poster_image_url == "https://example.com/lagaan.jpg"
    assert movie.trailer_youtube_url == "https://www.youtube.com/watch?v=oSIGQ0YkFxs"


def test_movie_list_is_complete():
    titles = [movie.title for movie in entertainment_center.movies]
    assert titles == ["Toy Story", "Million Dollar Baby", "Lagaan", "3 idiots"]
    for movie in entertainment_center.movies:
        assert movie.poster_image_url.startswith("https://")
        assert movie.trailer_youtube_url.startswith("https://www.youtube.com/watch?v=")
