import pandas as pd
from extract import extract_all, fetch_genres

def to_dataframe(rows):
    return pd.json_normalize(rows)

def unify_columns(df):
    df = df.copy()
    df["title"] = df["title"].fillna(df["name"])
    df["release_date"] = df["release_date"].fillna(df["first_air_date"])
    keep = ["id", "title", "media_type", "provider_name", "release_date",
            "vote_average", "vote_count", "popularity",
            "genre_ids", "original_language"]
    return df[keep]

def add_features(df):
    df = df.copy()
    df["release_date"] = pd.to_datetime(df["release_date"], errors="coerce")
    df["release_year"] = df["release_date"].dt.year
    df["era"] = pd.cut(df["release_year"],
                       bins=[0, 1999, 2009, 2019, 2100],
                       labels=["Pre-2000", "2000s", "2010s", "2020s"])
    df["rating_bucket"] = pd.cut(df["vote_average"],
                                 bins=[-1, 5, 6.5, 8, 10],
                                 labels=["Poor", "Mixed", "Good", "Great"])
    return df

def add_genres(df, genre_map):
    genres = df.explode("genre_ids")
    genres["genre"] = genres["genre_ids"].map(genre_map)
    return genres.dropna(subset=["genre"])

def clean(df, min_votes=50):
    df = df.drop_duplicates(subset=["id", "media_type", "provider_name"])
    return df[df["vote_count"] >= min_votes]

if __name__ == "__main__":
    genre_map = {**fetch_genres("movie"), **fetch_genres("tv")}
    df = clean(add_features(unify_columns(to_dataframe(extract_all(max_pages=2)))))
    genres = add_genres(df, genre_map)
    print(df.shape, genres.shape)
    print(genres["genre"].value_counts().head())