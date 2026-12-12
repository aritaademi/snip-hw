# Part A3 - Optimized Container Stop Times

| Container | Original Stop Time | Optimized Stop Time |
|---|---:|---:|
| redirect | 0.107 s | 0.640 s |
| web | 3.372 s | 0.436 s |
| gateway | 0.372 s | 0.412 s |

## Measurement method

Each optimized container was started independently using its optimized image. After confirming that it was running, its shutdown time was measured using PowerShell Measure-Command and `docker stop --time 10`.

All three containers exited successfully.

## Observations

- Web shutdown improved significantly, from 3.372 seconds to 0.436 seconds.
- Redirect shutdown took longer, from 0.107 seconds to 0.640 seconds. The optimized application now explicitly closes its HTTP and Redis clients during shutdown.
- Gateway shutdown was slightly longer, from 0.372 seconds to 0.412 seconds.

Dockerfile optimization primarily targets image size, build caching, and runtime security; it does not guarantee faster shutdown for every service.
