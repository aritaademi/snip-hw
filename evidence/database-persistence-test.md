# Part B - Links Database Persistence Test

## Test procedure

1. Created five short links.
2. Restarted the Links service using docker compose restart links.
3. Confirmed that the Links container returned to healthy status.
4. Retrieved all five links through the public Links API.

## Results

| Short Code | Destination | Result |
|---|---|---|
| DGQPsI | https://www.google.com | Found |
| 8HHZys | https://www.youtube.com | Found |
| 5vUGhC | https://www.wikipedia.org | Found |
| gB7Rg2 | https://www.github.com | Found |
| vkMkZf | https://www.python.org | Found |

## Conclusion

All five records remained available after the Links container restarted.
This confirms that the Links database data persists independently of
the application container, using its named Docker volume.
