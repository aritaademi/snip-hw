# Part B - Published Port Verification

The running Docker Compose services were inspected using docker compose ps.

Only the Gateway publishes a host port:

- Host: 20711
- Container: 8080

All other services expose only internal container ports.

| Service | Internal Port | Host Port |
|---|---:|---|
| Gateway | 8080 | 20711 |
| Web | 8080 | Not published |
| Links | 8000 | Not published |
| Redirect | 8000 | Not published |
| Analytics | 8000 | Not published |
| Analytics Worker | 8001 | Not published |
| Links DB | 5432 | Not published |
| Analytics DB | 5432 | Not published |
| Redis | 6379 | Not published |

Conclusion: The Gateway is the only externally accessible entry point.
