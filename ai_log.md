# AI Use Log
| Date | Tool | How I used it | My decisions / changes |
|------|------|---------------|------------------------|
| 12/11 | Claude | Summarized the project requirements and rubric; brainstormed topic ideas | I chose the TMDB streaming catalog topic |
| 12/11 | Claude | Step-by-step guidance on repo/container setup and Docker disk cleanup | I set up the repo and environment myself and reviewed each command before running it |
| 12/11 | Claude | Helped catch a silent bug in my discover request: sort_by was "popularity_desc" instead of "popularity.desc", so the API returned 200 but ignored the sort | I fixed the parameter and noted that status 200 alone doesn't guarantee a request worked as intended |
| 12/13 | Claude | Helped debug API ReadTimeout errors in Docker | I ran the curl -4/-6 tests myself; the container's IPv6 didn't work, so I forced IPv4 in urllib3 |