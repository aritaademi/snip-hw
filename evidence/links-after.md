# Part A2 - Optimized Links Image

Dockerfile improvements:
- Replaced the full Python image with python:3.12.16-slim-bookworm.
- Installed dependencies before copying application source.
- Created a non-root user with UID/GID 10001.
- Removed hardcoded database credentials.
- Removed development reload.
- Used exec-form CMD for better signal handling.
- Added .dockerignore.

## Image size comparison

| Version | Image size |
|---|---:|
| Before | 1.75 GB |
| After | 260 MB |

Approximate reduction: 85%.

## Security verification

Command:
docker run --rm --entrypoint id snip-links:after

Result:
uid=10001(app) gid=10001(app) groups=10001(app)

Database password inspection:
docker image inspect snip-links:after --format '{{json .Config.Env}}'

Finding:
No DB_PASSWORD or DB_PASSWORD_FILE is embedded in the image.
