from extract import extract_all, fetch_genres
from transform import to_dataframe, unify_columns, add_features, clean, add_genres

MAX_PAGES = 25

def run_pipeline(max_pages=MAX_PAGES):
    rows = extract_all(max_pages=max_pages)
    genre_map = {**fetch_genres("movie"), **fetch_genres("tv")}
    df = clean(add_features(unify_columns(to_dataframe(rows))))
    genres = add_genres(df, genre_map)
    df.drop(columns="genre_ids").to_csv("cache/catalog.csv", index=False)
    genres.to_csv("cache/catalog_genres.csv", index=False)
    print(f"Saved {len(df)} titles and {len(genres)} genre rows")


if __name__ == "__main__":
    run_pipeline()
