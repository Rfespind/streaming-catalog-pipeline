import sys, os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "code"))

import pandas as pd
from transform import unify_columns, add_features, clean, add_genres


def make_df():
    """Two fake TMDB rows: 1 movie and 1 TV show, so we know the right answers."""
    return pd.DataFrame([
        {"id": 1, "title": "Movie A", "name": None, "release_date": "2021-05-01",
         "first_air_date": None, "media_type": "movie", "provider_name": "Netflix",
         "vote_average": 8.5, "vote_count": 100, "popularity": 10,
         "genre_ids": [28, 12], "original_language": "en"},
        {"id": 2, "title": None, "name": "Show B", "release_date": None,
         "first_air_date": "1995-01-01", "media_type": "tv", "provider_name": "Netflix",
         "vote_average": 4.0, "vote_count": 10, "popularity": 5,
         "genre_ids": [18], "original_language": "en"},
    ])


def test_unify_fills_tv_title():
    df = unify_columns(make_df())
    assert df.loc[1, "title"] == "Show B"
    assert df.loc[1, "release_date"] == "1995-01-01"


def test_era_and_rating_buckets():
    df = add_features(unify_columns(make_df()))
    assert df.loc[0, "era"] == "2020s"
    assert df.loc[1, "era"] == "Pre-2000"
    assert df.loc[0, "rating_bucket"] == "Great"
    assert df.loc[1, "rating_bucket"] == "Poor"


def test_clean_drops_low_votes():
    df = clean(unify_columns(make_df()), min_votes=50)
    assert len(df) == 1
    assert df.iloc[0]["title"] == "Movie A"


def test_add_genres_explodes():
    df = unify_columns(make_df())
    genres = add_genres(df, {28: "Action", 12: "Adventure", 18: "Drama"})
    assert len(genres) == 3
    assert set(genres["genre"]) == {"Action", "Adventure", "Drama"}