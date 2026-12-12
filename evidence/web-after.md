# Part A2 - Optimized Web Image

| Measurement | Original | Optimized |
|---|---:|---:|
| Image size | 1.68 GB | 73.9 MB |
| Reduction | - | 95.6% |

## Verification

- Nginx configuration test: passed.
- GET /healthz: HTTP 200.
- GET /: HTTP 200; React application HTML served successfully.
- Nginx worker processes run as the non-root nginx user.
- Node.js is not installed in the final image.
- npm is not installed in the final image.
- No application passwords or database credentials in image environment variables.

## Dockerfile improvements

- Implemented a multi-stage Docker build.
- Used Node.js only for building the React application.
- Used npm ci for reproducible dependency installation.
- Used a lightweight, pinned, unprivileged Nginx image for runtime.
- Copied only the generated dist files into the final image.
- Removed Node.js, npm, and development dependencies from the final image.
- Configured Nginx to listen on port 8080.
