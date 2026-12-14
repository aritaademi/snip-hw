# Cleanup Service Test Evidence

## 1. Purpose

This test verifies that the Cleanup service communicates with the Links and Analytics services through their APIs and performs the configured retention operations. The Cleanup service does not connect directly to either database.

## 2. Configuration

| Variable | Value |
|---|---|
| LINKS_URL | http://links:8000 |
| ANALYTICS_URL | http://analytics:8000 |
| RETENTION_DAYS | 28 |

The cleanup service runs only when explicitly requested through the maintenance Compose profile.

## 3. Cleanup implementation

The cleanup service performs two operations:

1. Sends DELETE to /internal/expired on the Links service to delete expired links.
2. Sends DELETE to /internal/clicks?older_than_days=28 on the Analytics service to delete raw click records older than 28 days.

Daily click aggregates are preserved. The cleanup container does not connect directly to either database.

## 4. Initial cleanup execution

Command:

docker compose --profile maintenance run --rm cleanup

Result:

expired links deleted: 0; raw clicks older than 28 days deleted: 0

The cleanup container started successfully after the required databases and API services became healthy. The five original links remained available.

## 5. Expired-link deletion test

A temporary link with code EXP0711 was created specifically for this test. Its expiration timestamp was changed to one minute in the past using the Links service container and its existing database connection configuration.

Only the temporary test record was modified.

The cleanup job was executed again.

Result:

expired links deleted: 1; raw clicks older than 28 days deleted: 0

The cleanup service successfully identified and deleted the expired link.

## 6. Verification after cleanup

The temporary link was checked using:

curl.exe -i http://localhost:20711/api/links/EXP0711

Result:

HTTP/1.1 404 Not Found
{"detail":"no such link"}

The five original links were also checked:

| Short code | Original destination | Result |
|---|---|---|
| DGQPsI | https://www.google.com | Available |
| 8HHZys | https://www.youtube.com | Available |
| 5vUGhC | https://www.wikipedia.org | Available |
| gB7Rg2 | https://www.github.com | Available |
| vkMkZf | https://www.python.org | Available |

All five original links remained available, and their expires_at values were null.

## 7. Repeatability check

The cleanup job was executed once more.

Result:

expired links deleted: 0; raw clicks older than 28 days deleted: 0

The temporary link continued to return HTTP 404. This confirms that repeated cleanup execution does not delete unrelated records.

## 8. Conclusion

The cleanup test completed successfully.

The results demonstrate that:

- The cleanup service starts through the maintenance profile.
- It waits for the required API services to become healthy.
- It communicates with Links and Analytics through internal APIs.
- It successfully deletes expired links.
- It executes the analytics raw-click retention operation.
- It does not require direct database access.
- The five original links remain unaffected.
- Repeated cleanup execution is safe.
