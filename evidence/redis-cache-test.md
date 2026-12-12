# Part B - Redis Cache Test

## Objective
Verify that Redirect replicas share a Redis cache.

## Test
Two consecutive requests were sent to:

http://localhost:20711/r/DGQPsI

## Results

| Request | Cache Result | Redirect Replica |
|---|---|---|
| 1 | MISS | redirect/2d21239f9e7f |
| 2 | HIT | redirect/c4e9344e5554 |

Both requests returned HTTP 302 and redirected to https://www.google.com.

## Conclusion

The first request retrieved the link from the Links service and populated Redis.
The second request was handled by a different Redirect replica and retrieved
the cached link successfully.

This confirms that all Redirect replicas share the Redis cache.

The configured cache TTL is 30 seconds, after which cached entries expire.
