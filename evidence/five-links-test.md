# Part B - Five Short Links Verification

Five short links were created through the Links API.

| Short Code | Destination | HTTP Status |
|---|---|---|
| DGQPsI | https://www.google.com | 302 |
| 8HHZys | https://www.youtube.com | 302 |
| 5vUGhC | https://www.wikipedia.org | 302 |
| gB7Rg2 | https://www.github.com | 302 |
| vkMkZf | https://www.python.org | 302 |

All five links returned HTTP 302 Found with the correct Location header.

Requests were handled by all three Redirect replicas, confirming that
the gateway distributes requests across the replicated service.

All five first requests returned cache MISS, as expected for newly
created links.
