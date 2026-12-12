
"""Cleanup batch job.

Deletes expired links and old raw click events through internal APIs.
This service never connects directly to a database.
"""

import logging
import sys

import httpx

from .common import env, env_int

LINKS_URL = env("LINKS_URL", "http://links:8000")
ANALYTICS_URL = env("ANALYTICS_URL", "http://analytics:8000")
RETENTION_DAYS = env_int("RETENTION_DAYS", 30)

logging.basicConfig(
    level=env("LOG_LEVEL", "INFO"),
    format="%(asctime)s cleanup %(levelname)s %(message)s",
)

log = logging.getLogger("cleanup")
logging.getLogger("httpx").setLevel(logging.WARNING)


def main() -> int:
    try:
        with httpx.Client(timeout=30) as http:
            # Ask Links to delete expired links.
            links = http.delete(f"{LINKS_URL}/internal/expired")
            links.raise_for_status()

            # Ask Analytics to delete old raw click events.
            clicks = http.delete(
                f"{ANALYTICS_URL}/internal/clicks",
                params={"older_than_days": RETENTION_DAYS},
            )
            clicks.raise_for_status()

        log.info(
            "expired links deleted: %s; raw clicks older than %s days deleted: %s",
            links.json()["deleted"],
            RETENTION_DAYS,
            clicks.json()["deleted"],
        )
        return 0

    except httpx.HTTPStatusError as exc:
        log.error(
            "cleanup failed: HTTP %s from %s",
            exc.response.status_code,
            exc.request.url,
        )
        return 1

    except httpx.RequestError as exc:
        log.error("cleanup failed: request error: %s", exc)
        return 1

    except Exception:
        log.exception("cleanup failed unexpectedly")
        return 1


if __name__ == "__main__":
    sys.exit(main())
