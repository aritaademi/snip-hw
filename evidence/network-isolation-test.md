# Part B - Docker Network Isolation Verification

The actual Docker network memberships were inspected using
docker network inspect.

## Results

| Network | Connected Containers | Internal |
|---|---|---|
| links-db-net | links, links-db | Yes |
| analytics-db-net | analytics, analytics-db, analytics-worker-1, analytics-worker-2 | Yes |
| redirect-redis | redis, redirect-1, redirect-2, redirect-3 | Yes |
| analytics-redis | redis, analytics, analytics-worker-1, analytics-worker-2 | Yes |

## Findings

- The Links database is connected only to the Links service.
- The Analytics database is connected only to Analytics and its workers.
- Redirect replicas share Redis.
- Analytics and Analytics Workers share Redis.
- Both database networks are internal.
- Neither database is directly connected to the Gateway.

## Conclusion

The actual running container memberships match the intended
least-privilege network architecture.
