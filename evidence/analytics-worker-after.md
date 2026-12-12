# Part A2 - Optimized Analytics Worker Image

## Dockerfile improvements
- Replaced the full Python image with python:3.12.16-slim-bookworm.
- Removed pytest, black and ipython from the production image.
- Installed dependencies before copying application source.
- Created a non-root user with UID/GID 10001.
- Added .dockerignore.
- Used exec-form CMD.
- Exposed the worker health and metrics port 8001.

## Application improvement
- Reduced Redis XREADGROUP blocking interval from 5000 ms to 500 ms.
- This allows the worker to notice SIGTERM sooner.

## Image size comparison

| Version | Image size |
|---|---:|
| Before | 1.79 GB |
| After | 208 MB |

Approximate reduction: 88.4%.

## Security verification

Container user:
uid=10001(app) gid=10001(app) groups=10001(app)

Image environment inspection:
No DB_PASSWORD or REDIS_PASSWORD is embedded in the image.
