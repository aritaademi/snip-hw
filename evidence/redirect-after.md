# Part A2 - Redirect Optimized Image

- Original image size: 1.86 GB
- Optimized image size: 248 MB
- Image-size reduction: approximately 87%
- Docker build: successful
- Python syntax checks: successful (main.py and common.py)
- Container user: uid=10001(app), gid=10001(app)
- Hardcoded database/Redis passwords in image environment: none found

The optimized image uses a pinned slim Python base image, installs
dependencies before application code, runs as a non-root user, and
starts Uvicorn directly using exec-form CMD.

The application closes its HTTP and Redis clients during shutdown,
preserves Redis cache fallback behavior, and re-raises HTTP errors
when the Links service is unavailable.
