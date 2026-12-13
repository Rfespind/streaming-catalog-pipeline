# AI Use Log
| Date | Tool | How I used it | My decisions / changes |
|------|------|---------------|------------------------|
| 12/11 | Claude | Summarized the project requirements and rubric; brainstormed topic ideas | I chose the TMDB streaming catalog topic |
| 12/11 | Claude | Step-by-step guidance on repo/container setup and Docker disk cleanup | I set up the repo and environment myself and reviewed each command before running it |
| 12/11 | Claude | Helped catch a silent bug in my discover request: sort_by was "popularity_desc" instead of "popularity.desc", so the API returned 200 but ignored the sort | I fixed the parameter and noted that status 200 alone doesn't guarantee a request worked as intended |
| 12/13 | Claude | Helped debug API ReadTimeout errors in Docker | I ran the curl -4/-6 tests myself; the container's IPv6 didn't work, so I forced IPv4 in urllib3 |
| 12/13 | Claude | Wrote unit tests (test_transform.py) using small fake data at my request | I ran pytest and confirmed all tests passed; I can explain what each assert checks |
| 12/13 | Claude | When assisting with transform/pipeline code, Claude had the output save to a data/ folder | When I checked my work against the project template and rubric, I corrected it to save to cache/ (cache/catalog.csv, cache/catalog_genres.csv) and updated pipeline.py and app.py |
