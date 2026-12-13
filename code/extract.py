import os, json, requests
from dotenv import load_dotenv

import socket
import urllib3.util.connection as urllib3_conn
urllib3_conn.allowed_gai_family = lambda: socket.AF_INET

load_dotenv()
API_KEY = os.getenv("TMDB_API_KEY")
BASE_URL = "https://api.themoviedb.org/3"
CACHE_DIR = "cache/raw"
PROVIDERS = {
    "Paramount+": 2303,
    "Netflix": 8,
    "HBO Max": 1899,
    "Disney+": 337
    }
MEDIA_TYPES = ["movie", "tv"]

def fetch_page(provider_id, media_type, page):
    url = f"{BASE_URL}/discover/{media_type}"
    params = {
        "api_key": API_KEY,
        "with_watch_providers": provider_id,
        "watch_region": "US",
        "sort_by": "popularity.desc",
        "page": page,
    }
    try:
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        print(f"Error on {media_type} {provider_id} p{page}: {type(e).__name__}")
        return None

def fetch_page_cached(provider_id, media_type, page):
    path = os.path.join(CACHE_DIR, f"{provider_id}_{media_type}_p{page}.json")
    if os.path.exists(path):
        with open(path) as f:
            return json.load(f)

    data = fetch_page(provider_id, media_type, page)
    if data is not None:
        os.makedirs(CACHE_DIR, exist_ok=True)
        with open(path, "w") as f:
            json.dump(data, f)
    return data

def fetch_all_pages(provider_id, media_type, max_pages=None):
    first = fetch_page_cached(provider_id, media_type, 1)
    if first is None:
        return []
    results = list(first["results"])
    last_page = min(first["total_pages"], max_pages or 500)
    for page in range(2, last_page + 1):
        data = fetch_page_cached(provider_id, media_type, page)
        if data is None:
            continue

        results.extend(data["results"])
    return results

def extract_all(max_pages=None):
    all_rows = []
    for provider_name, provider_id in PROVIDERS.items():
        for media_type in MEDIA_TYPES:
            rows = fetch_all_pages(provider_id, media_type, max_pages)
            for row in rows:
                row["provider_name"] = provider_name
                row["media_type"] = media_type
            all_rows.extend(rows)
            print(f"{provider_name} {media_type}: {len(rows)} rows")
    return all_rows

def fetch_genres(media_type):
    url = f"{BASE_URL}/genre/{media_type}/list"
    response = requests.get(url, params={"api_key": API_KEY}, timeout=20)
    response.raise_for_status()
    return {g["id"]: g["name"] for g in response.json()["genres"]}

if __name__ == "__main__":
    rows = extract_all(max_pages=2)
    print("TOTAL:", len(rows))
    print(rows[0]["provider_name"], rows[0]["media_type"])

    genres = fetch_genres("movie")
    print(len(genres), genres[28])