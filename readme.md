# Streaming Catalog Pipeline: How Does Paramount+ Stack Up?

An IST356 final project. This data pipeline pulls the most popular movies and TV shows on **Paramount+, Netflix, HBO Max and Disney+ (US)** from the TMDB API, cleans and combines them, and compares the services' genre mix, ratings and catalog age in a Streamlit dashboard.

## Project Description

As an incoming Paramount+ programming intern, I wanted to know how Paramount+'s catalog compares to its biggest competitors.

**Audience:** content strategy and programming teams who want a quick view of where a service's catalog is strong or thin compared to competitors.

**Key findings (from my run):**
- Paramount+ leans hardest into Comedy, which is about 17% of its catalog, more than any other service.
- Paramount+ has the lowest median rating of the four services, and Netflix has the highest.
- Netflix has the freshest catalog (about 45% from the 2020s). Paramount+ has the largest share of pre-2000 titles.

## Pipeline

1. **Extract** (`code/extract.py`): calls TMDB's `/discover/movie` and `/discover/tv` for each service, with pagination, a timeout and try/except error handling. Each page is cached as JSON in `cache/raw/`, so reruns don't hit the API again. It also pulls the genre id → name lookup.
2. **Transform** (`code/transform.py`): `pd.json_normalize` flattens the results; `fillna` merges the movie and TV columns (`title`/`name`, `release_date`/`first_air_date`); `pd.to_datetime` and `pd.cut` add release year, era and rating buckets; `explode` and `map` turn genre id lists into genre names; duplicates and titles with fewer than 50 votes are removed.
3. **Load** (`code/pipeline.py`): runs extract → transform and saves `cache/catalog.csv` (one row per title per service) and `cache/catalog_genres.csv` (one row per title per genre).
4. **Visualize** (`code/app.py`): a Streamlit + Plotly dashboard with filters, KPI cards, genre mix, rating distribution, catalog age and a searchable table.

## Folder Layout

| Folder / File | What's there |
| --- | --- |
| `code/` | `extract.py`, `transform.py`, `pipeline.py`, `app.py`, and `experiments/` (my early notebooks) |
| `tests/` | `test_transform.py` (unit tests) and `test_smoke.py` (smoke tests) |
| `cache/` | `raw/` API responses (gitignored) and the pipeline output CSVs |
| `.env.example` | Template for the TMDB API key (the real `.env` is never committed) |
| `ai_log.md` | Log of every way I used AI on this project |
| `requirements.txt` | Extra packages (`python-dotenv`) |

## How to Run

1. Fork or clone this repo and open it in the devcontainer (**Reopen in Container**).
2. Get a free API key at [themoviedb.org](https://www.themoviedb.org/settings/api).
3. Copy `.env.example` to `.env` and add your key: `TMDB_API_KEY=your_key_here`
4. From the repository root, run:

```bash
pip install -r requirements.txt
python code/pipeline.py
streamlit run code/app.py --server.address 0.0.0.0
```

The first pipeline run makes about 200 API calls and takes a few minutes. Later runs use the cache.

## Running Tests

```bash
pytest tests -v
```

- **Unit tests** (`tests/test_transform.py`) run each transform function on small fake data where I know the right answer.
- **Smoke tests** (`tests/test_smoke.py`) run the full pipeline and load the Streamlit app to make sure neither crashes.

## Data Source

[The Movie Database (TMDB) API](https://www.themoviedb.org/), using the `/discover` and `/genre` endpoints with US watch-provider filters.

This product uses the TMDB API but is not endorsed or certified by TMDB.

## Limitations and Next Steps

- I only pulled the top 25 pages (~500 titles) per service and type, sorted by popularity, so this compares each service's most popular titles, not its full library.
- TMDB provider data is US-only and changes over time, so results depend on the run date.
- Ratings come from TMDB users, not the general audience.
- **Next steps:** add Hulu and Prime Video, schedule runs to track catalogs over time, and add runtime and budget data from `/movie/{id}`.

## AI Use Statement

I used Claude (Anthropic) mainly to debug code and to fix loading and connectivity issues, such as Docker's IPv6 networking blocking my API calls and the Streamlit app. At my request, it also wrote parts of the code (`pipeline.py`, the tests and `app.py`) and drafted this README, which I reviewed and edited. I made the project decisions myself. Every AI interaction is logged in `ai_log.md`.
