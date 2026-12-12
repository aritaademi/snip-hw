# Part A2 - Cleanup Optimized Image

- Original image size: 1.64 GB
- Optimized image size: 192 MB
- Image-size reduction: approximately 88.3%
- Docker build: successful
- Python syntax check: successful
- Container user: uid=10001(app), gid=10001(app)
- Hardcoded database/Redis passwords in image environment: none found

The optimized image uses a slim Python base image, installs dependencies
before copying application code, runs as a non-root user, and uses
exec-form CMD. Cleanup remains a one-shot batch task and does not expose
a network port.
