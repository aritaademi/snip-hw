# Part A2 - Optimized Analytics Image

## Dockerfile improvements
- Replaced Ubuntu with python:3.12.16-slim-bookworm.
- Removed unnecessary system packages.
- Installed dependencies before copying application source.
- Created a non-root user with UID/GID 10001.
- Removed the hardcoded database password.
- Used exec-form CMD.
- Added .dockerignore.

## Image size comparison

| Version | Image size |
|---|---:|
| Before | 901 MB |
| After | 263 MB |

Approximate reduction: 70.8%.

## Security verification

Command:
docker run --rm --entrypoint id snip-analytics:after

Result:
uid=10001(app) gid=10001(app) groups=10001(app)

Image environment inspection:
No DB_PASSWORD or REDIS_PASSWORD is embedded in the image.
