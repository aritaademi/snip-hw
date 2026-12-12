# Part A2 - Optimized Gateway Image

## Image size

| Measurement | Original | Optimized |
|---|---:|---:|
| Image size | 240 MB | 73.7 MB |

## Verification

- `nginx -t`: passed.
- `GET /healthz`: HTTP 200 OK.
- `GET /internal/expired`: HTTP 404, as required.
- Runtime user: nginx (UID/GID 101).
- Nginx runs using the unprivileged image.
- Gateway listens on port 8080 inside the container.

## Dockerfile improvements

- Uses `nginxinc/nginx-unprivileged:1.27.5-alpine`.
- Uses a lightweight Alpine-based Nginx image.
- Configures upstream services through environment variables.
- Uses port 8080 for unprivileged operation.
- Copies only the required Nginx templates.
